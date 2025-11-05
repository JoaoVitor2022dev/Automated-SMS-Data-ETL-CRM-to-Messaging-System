# 📊 Automação de Relatório – Envio de SMS para Cobrança

## 🧩 Descrição do Projeto

Esta automação foi desenvolvida para **gerar e formatar relatórios de clientes extraídos do CRM**, com o objetivo de preparar os dados para **envio de mensagens SMS de cobrança** por meio de uma plataforma externa de disparo.

O sistema realiza todo o fluxo automaticamente — desde o tratamento da base até a geração dos arquivos finais que são utilizados tanto no envio quanto na atualização do CRM.

---

## ⚙️ Funcionalidades Principais

1. **Importação da base original**  
   - Recebe a base exportada do CRM em um formato padrão definido pela equipe de cobrança.

2. **Formatação dos dados**  
   - Adiciona o prefixo internacional **“55”** aos números de telefone.  
   - Padroniza os formatos de colunas, nomes e números.  
   - Valida os campos obrigatórios para o envio de SMS.

3. **Geração de arquivos de saída**  
   O sistema gera **dois arquivos principais**:
   - **Arquivo 1 – Base para envio:**  
     Contém as colunas `destination` (número com DDI) e `name` (nome do cliente).  
     → Usado diretamente pelo sistema de disparo de SMS.
   - **Arquivo 2 – Base de retorno:**  
     Contém as colunas `código` e `validação`, sendo:
       - `código`: identificador do cliente no CRM;  
       - `validação`: mensagem `"SMS ENVIADO"` usada para atualização do status no CRM.

4. **Integração com o CRM**  
   - Após o envio, o segundo arquivo é utilizado para atualizar automaticamente o status dos clientes no CRM, informando quais mensagens foram efetivamente disparadas.

---

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**
- **Pandas** (tratamento e manipulação de dados)
- **OpenPyXL / xlwt** (geração de planilhas Excel)
- **Automação de arquivos CSV/XLSX**
- **Integração com CRM via importação/exportação de planilhas**

---

## 🚀 Benefícios e Resultados

- Processo de formatação e geração **100% automatizado**  
- Redução de erros manuais no envio de SMS  
- Agilidade e consistência na atualização do CRM  
- Melhoria significativa na eficiência da equipe de cobrança  

