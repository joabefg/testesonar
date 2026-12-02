## 1. Preparando o SonarQube no Docker
```
docker run -d  --name sonar -p 9000:9000 sonarqube:community
```
Acesse http://localhost:9000 com usuário e senha admin
Troque a senha: Sen@1sigadmin
## 2. Criando o projeto no SonarQube
Dentro do SonarQube:
1. Clique em criar projeto manualmente.
2. Nome: Projeto Alunos.
3. Project Key: projeto-alunos.
4. Gere um token de acesso (token de análise).
5. Guarde esse token, pois será utilizado pelo GitHub Actions.
Analyze "Projeto Alunos": sqp_5d17d47dc12153c0deb25ed7b3a2f9b700923d76
## 3. Criando o repositório Git
1. Crie o app.py
2. Crie o sonar-project.properties
## 4. Configurando o GitHub Actions
Crie o arquivo .github/workflows/sonar.yml
## 5. Configurando o Runner no computador
No GitHub:
1. Entre no seu repositório, crie e configure se necessário.
2. Acesse Settings.
3. Entre em Actions → Runners.
4. Clique em New self-hosted runner.
5. Escolha Windows e arquitetura x64.
6. O GitHub apresentará os comandos para baixar, configurar e iniciar o Runner.
## 6. Responda ao iniciar o github actions
Responda às perguntas de configuração normalmente:
- URL do repositório: endereço do seu GitHub.
- Token: token fornecido pelo GitHub.
- Runner group: pressione Enter.
- Runner name: runner-local.
- Additional labels: pressione Enter.
- Work folder: _work.
- anote o token: BZBFWPM4C4ZXFSHUELYYMA3LB74OA
## 7. Cadastrando o token no GitHub
Não coloque o token diretamente no código!
No repositório:
1. Acesse Settings.
2. Entre em Secrets and variables → Actions.
3. Clique em New repository secret.
4. Nome: SONAR_TOKEN.
5. Cole o token gerado no SonarQube.
