#!/bin/bash
cd "C:\Users\luiz.pinheiro\Desktop\VINI\PESSOAL\INICIATIVAS\05_TELEGRAM_PIPELINE"
while true; do
  grep -q "Concluido" log_transcricao_claude.txt 2>/dev/null && grep -q "Concluido" log_modulo1_llmdl.txt 2>/dev/null && break
  sleep 30
done
python 18_transcrever_modulo1.py
