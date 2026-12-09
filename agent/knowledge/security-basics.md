# Fundamentos de segurança da informação

Este material apresenta conceitos básicos de cibersegurança com foco em prevenção, redução de riscos e proteção de sistemas e informações.

## Vulnerabilidade

Uma vulnerabilidade é uma falha ou fraqueza em um sistema, processo ou configuração que pode ser aproveitada e causar um problema.

**Exemplo:** um servidor que não recebe atualizações pode conter uma falha conhecida que permita acesso indevido.

## Ameaça

Uma ameaça é algo que pode causar dano ao sistema ou às informações. Pode ser uma pessoa, um evento ou uma situação, como um atacante, um erro humano, uma falha de equipamento ou um desastre natural.

**Exemplo:** um e-mail de phishing é uma ameaça quando tenta induzir alguém a revelar sua senha.

## Risco

Risco é a possibilidade de uma ameaça aproveitar uma vulnerabilidade e causar impacto. A avaliação considera tanto a chance de isso acontecer quanto a gravidade das consequências.

**Exemplo:** se uma conta importante não usa autenticação multifator e alguém obtém sua senha, há risco de acesso não autorizado. O risco aumenta conforme a probabilidade de a senha ser descoberta e o impacto do acesso.

Uma vulnerabilidade não significa, por si só, que um incidente ocorreu. O risco depende do contexto, das ameaças possíveis e dos controles existentes.

## Tríade CIA

CIA vem de *Confidentiality, Integrity and Availability*, ou **Confidencialidade, Integridade e Disponibilidade**. Esses três princípios ajudam a pensar no que a segurança precisa proteger.

- **Confidencialidade:** somente pessoas ou sistemas autorizados podem acessar a informação.
  **Exemplo:** restringir dados de clientes a funcionários que precisam deles para trabalhar.
- **Integridade:** a informação permanece correta e completa, e alterações só são feitas de forma autorizada.
  **Exemplo:** controlar quem pode alterar registros financeiros e manter um histórico dessas mudanças.
- **Disponibilidade:** sistemas e informações ficam acessíveis quando usuários autorizados precisam deles.
  **Exemplo:** manter backups testados para recuperar arquivos após uma falha de hardware.

Uma medida de segurança pode ajudar um princípio e afetar outro. Por isso, as proteções devem ser escolhidas considerando o uso legítimo do sistema.

## Boas práticas de segurança

- **Use senhas únicas e fortes.** Um gerenciador de senhas ajuda a criar e guardar senhas diferentes para cada serviço.
- **Ative autenticação multifator.** Ela acrescenta uma verificação além da senha e reduz o impacto de uma senha descoberta.
- **Mantenha sistemas e dependências atualizados.** Instale atualizações de fontes confiáveis para corrigir falhas conhecidas.
- **Aplique o menor privilégio.** Cada pessoa e serviço deve ter somente as permissões necessárias para sua tarefa.
- **Faça backups e teste a restauração.** Uma cópia que nunca foi testada pode não ajudar na recuperação.
- **Proteja informações sensíveis.** Limite o acesso e use criptografia quando apropriado, tanto no armazenamento quanto na transmissão.
- **Não exponha segredos.** Não coloque senhas, chaves ou tokens em repositórios, capturas de tela ou mensagens; use mecanismos apropriados de armazenamento.
- **Valide dados de entrada e trate erros com cuidado.** Isso ajuda a evitar comportamentos inesperados e a exposição de detalhes internos.
- **Monitore e registre eventos relevantes.** Proteja os registros e evite armazenar neles senhas, tokens ou dados pessoais desnecessários.
- **Desconfie de pedidos inesperados.** Verifique por outro canal solicitações urgentes de senhas, pagamentos ou acesso.
- **Prepare-se para incidentes.** Saiba quem deve ser avisado e como preservar evidências e recuperar os serviços com segurança.

Boas práticas reduzem riscos, mas nenhuma medida isolada garante segurança completa. Revise as proteções conforme os sistemas e as ameaças mudam.
