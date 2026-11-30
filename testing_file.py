import json
from unittest.mock import patch, MagicMock
import openai
import ai_project_check_list  


CONFIG_FALSA = {
    "configs": {
        "model": "modelo-teste",
        "effort": "low",
        "max_output_token": 100,
        "stream": False,
        "temperature": 0.5,
        "role_system_content": "Você cria checklists.",
    }
}


def test_user_input_repete_ate_receber_texto():
    with patch("builtins.input", side_effect=["", "", "comprar pão"]) as input_falso:
        resultado = ai_project_check_list.user_input_func()

    assert resultado == "comprar pão"
    assert input_falso.call_count == 3


def test_config_json_le_o_arquivo(tmp_path, monkeypatch):
    (tmp_path / "config.json").write_text(json.dumps(CONFIG_FALSA), encoding="utf-8")
    monkeypatch.chdir(tmp_path)

    assert ai_project_check_list.config_json_func() == CONFIG_FALSA


def test_calling_llm_imprime_resposta_sem_chamar_api(capsys):
    cliente_falso = MagicMock()
    cliente_falso.responses.create.return_value.output_text = "- item 1\n- item 2"

    with patch("ai_project_check_list.creating_client", return_value=cliente_falso), \
         patch("ai_project_check_list.config_json_func", return_value=CONFIG_FALSA), \
         patch("builtins.input", return_value="organizar a mudança"):
        ai_project_check_list.calling_llm()

    assert "- item 1" in capsys.readouterr().out

    argumentos = cliente_falso.responses.create.call_args.kwargs
    assert argumentos["model"] == "modelo-teste"
    assert argumentos["input"][0]["content"] == "Você cria checklists."
    assert argumentos["input"][1]["content"] == "organizar a mudança"


def test_calling_llm_trata_timeout(capsys):
    cliente_falso = MagicMock()
    cliente_falso.responses.create.side_effect = openai.APITimeoutError(
        request=MagicMock()  # requisição falsa, só para criar o erro
    )

    with patch("ai_project_check_list.creating_client", return_value=cliente_falso), \
         patch("ai_project_check_list.config_json_func", return_value=CONFIG_FALSA), \
         patch("builtins.input", return_value="qualquer texto"):
        ai_project_check_list.calling_llm()

    assert "muito tempo" in capsys.readouterr().out