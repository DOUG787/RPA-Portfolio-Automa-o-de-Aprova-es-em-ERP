"""
robo_aprovacao_erp.py

Robô de RPA (PyAutoGUI) que automatiza um fluxo repetitivo de aprovação
em um ERP corporativo. Versão sanitizada de um projeto real — nomes de
empresa, rotinas e caminhos internos foram generalizados.

Fluxo:
1. Abre o módulo de aprovação no ERP
2. Procura o cabeçalho que identifica se há registros pendentes
3. Caso existam registros pendentes -> marca o checkbox e aprova
4. Caso NÃO existam registros pendentes -> fecha a aba (botão de fallback)
   em vez de travar o robô com uma exceção
5. Encerra a tela atual e aciona o próximo robô da esteira de automação
"""

import os
import sys
import time
import subprocess
from datetime import datetime

import pyautogui
from dotenv import load_dotenv

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.image_finder import localizar_imagem, clicar_se_encontrar

# =========================
# CONFIGURAÇÃO
# =========================

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.2

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "..", "assets", "imagens")

load_dotenv()

# Próximo robô da esteira de automação (ajuste para o seu cenário real)
PROXIMO_ROBO = os.path.join(BASE_DIR, "main.py")


def wait(seconds):
    """Pequena margem de segurança além do tempo informado, para dar
    tempo da interface reagir antes do próximo comando."""
    time.sleep(seconds + 2)


def log(msg):
    print(msg)
    with open("logs.txt", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} - {msg}\n")


def imagem(nome_arquivo):
    return os.path.join(ASSETS_DIR, nome_arquivo)


def encerrar_e_executar_proximo():
    """Fecha a tela atual e dispara o próximo robô da esteira."""
    log("Encerrando execução atual (Alt+F4)")
    pyautogui.hotkey("alt", "f4")
    wait(1)

    log(f"Acionando próximo robô: {PROXIMO_ROBO}")
    subprocess.run([sys.executable, PROXIMO_ROBO])

    sys.exit()


def abrir_modulo_erp():
    log("Abrindo módulo de aprovação no ERP")
    wait(10)

    if clicar_se_encontrar(imagem("botao_procurar.png"), log_fn=log):
        log("Botão 'Procurar' acionado")
    else:
        log("Botão 'Procurar' não encontrado — seguindo mesmo assim")

    wait(10)

    pyautogui.write("modulo.aprovacao", interval=0.05)
    pyautogui.press("enter")
    time.sleep(3)

    pyautogui.press("tab", presses=9)
    wait(1)
    pyautogui.press("down")
    pyautogui.press("tab", presses=3)
    wait(1)
    pyautogui.press("enter")
    time.sleep(3)


def processar_aprovacao():
    """
    Procura o cabeçalho que indica registros pendentes.
    - Se encontrar: marca o checkbox e aprova.
    - Se NÃO encontrar: não há nada para aprovar nesta execução — em vez
      de travar com uma exceção, tenta fechar a aba via botão de fallback
      e segue para o próximo robô.
    """
    OFFSET_X = -140
    OFFSET_Y = 2

    log("Procurando cabeçalho de registros pendentes")

    header = None
    for tentativa in range(5):
        header = localizar_imagem(
            imagem("header_registros.png"),
            confidence=0.8,
            region=(0, 300, 700, 500),
        )
        if header:
            log(f"Cabeçalho encontrado na tentativa {tentativa + 1}")
            break
        time.sleep(1)

    if not header:
        log("❌ Nenhum registro pendente encontrado — pulando aprovação")

        if clicar_se_encontrar(imagem("botao_fechar_aba.png"), log_fn=log):
            log("Aba fechada via botão de fallback")
        else:
            log("⚠️ Botão de fallback 'fechar_aba' também não encontrado")

        wait(5)
        encerrar_e_executar_proximo()
        return  # nunca chega aqui (sys.exit já foi chamado), mas deixa explícito

    # Há registros pendentes: marca o checkbox
    log(f"Centro do cabeçalho: ({header.x}, {header.y})")
    checkbox_x = header.x + OFFSET_X
    checkbox_y = header.y + OFFSET_Y

    pyautogui.moveTo(checkbox_x, checkbox_y, duration=0.5)
    pyautogui.click()
    log(f"✅ Checkbox marcado em ({checkbox_x}, {checkbox_y})")

    wait(12)

    log("Procurando botão 'Aprovar'")
    if clicar_se_encontrar(imagem("botao_aprovar.png"), log_fn=log):
        log("Aprovação concluída com sucesso")
    else:
        log("⚠️ Botão 'Aprovar' não encontrado")

    wait(10)


def main():
    log("=== Início da execução: robo_aprovacao_erp ===")
    abrir_modulo_erp()
    processar_aprovacao()
    encerrar_e_executar_proximo()


if __name__ == "__main__":
    main()
