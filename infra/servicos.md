**banco**
- O que faz: Guarda a tabela `documentos` com os trechos e vetores das ordens de serviço e normas regulamentadoras do Assistente de Manutenção Segura para buscar casos parecidos.
- Verificação de saúde: Garante que o PostgreSQL aceita conexões na porta 5432, mas não garante que a senha, a extensão de vetores ou a tabela existam.

**objetos**
- O que faz: Armazena em `projeto` os arquivos brutos, dados processados, índices, modelos e avaliações do projeto em cinco pastas separadas.
- Verificação de saúde: Garante que o servidor de arquivos MinIO está de pé na porta 9000, mas não garante que as credenciais de acesso ou as cinco pastas existam.

**modelo**
- O que faz: Roda o modelo de linguagem local Ollama na rede interna para analisar a descrição da ordem de serviço sem enviar dados para fora da máquina.
- Verificação de saúde: Garante que o servidor do Ollama responde ao comando `ollama list`, mas não garante que algum modelo já tenha sido baixado.

**automacao**
- O que faz: Orquestra fluxos automáticos no n8n na porta 5678 para receber ordens de serviço, chamar a interface do projeto e encaminhar alertas.
- Verificação de saúde: Garante que a rota `/healthz` devolve `ok`, mas não garante que o editor terminou de carregar nem que exista algum fluxo configurado.

**rastros**
- O que faz: Registra localmente no Phoenix, na porta 6006, o histórico das decisões e chamadas do projeto para auditoria de segurança sem enviar dados para a nuvem.
- Verificação de saúde: Garante que a página inicial abre na porta 6006, mas não garante que os rastros estejam sendo recebidos nem gravados no volume.

**api**
- O que faz: Expõe na porta 8000 a interface de programação do projeto, prepara o banco e as pastas na subida e recebe os casos em `/decidir`.
- Verificação de saúde: Garante que a rota `/health` responde com código 200, mas não garante que o campo `pronto` seja verdadeiro se algum outro serviço cair.

**Observação da execução**
Na primeira conferência faltava um arquivo da interface e a execução falhou; ao tentar subir de novo, os volumes já estavam criados com outra senha e precisaram ser apagados com `down -v`, até que os seis serviços subissem saudáveis.
