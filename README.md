# Imagina_ai · Atelier de oficinas

Aplicação operacional local em Streamlit, com registros persistentes em SQLite, validação e métricas calculadas. Projeto independente de voluntariado/prototipagem; os dados de demonstração não são resultados oficiais de uma ONG.

> **At a glance**  
> Organize creative workshops from intake to return. This local Streamlit prototype stores workshop records and paired artwork in SQLite, calculates return and facilitation metrics, and supports corrections and CSV export.  
> [Open the dashboard screenshots](docs/screenshots/dashboard-desktop.png) · [View the mobile layout](docs/screenshots/dashboard-mobile.png) · [Run locally](#executar)

**Evidence & limits:** The demo data is fictional. AI image generation is not integrated; returned work is uploaded by a facilitator. No psychological outcomes or NGO deployment are claimed.

## Problema atendido

Organizar atividades criativas por código anônimo de oficina, acompanhar recebimento/criação/devolução e guardar o desenho e o resultado lado a lado.

## Fluxo funcional

1. Em **Registrar / corrigir**, preencha e salve a operação. A seleção superior permite corrigir um registro existente.
2. Para cadastrar outra operação, use **Iniciar outro registro**. Repetir o envio do mesmo formulário não duplica o registro.
3. Em **Visão de impacto**, filtre por período, local/oficina, tipo/tema e etapa quando disponível.
4. Exporte o recorte em CSV. Nos projetos de coleta, baixe o modelo, importe o CSV e confirme a prévia. Lotes inválidos não gravam parcialmente; reimportações idênticas são ignoradas.
5. **Explorar demonstração** abre exemplos identificados, desativa edição e nunca os grava no banco operacional.

## Métricas e origem

Atividades registradas (não crianças únicas); atividades devolvidas; taxa de devolução (devolvidas/registradas); minutos de facilitação informados. As métricas usam a data da oficina e o estado atual, não a data de conclusão.

Fonte: registros locais informados pelo operador; sem verificação independente. Campo `updated_at` guarda a última alteração em UTC. Cada indicador respeita os filtros. Nos painéis de coleta, a variação compara dois períodos contíguos de igual duração; ausência de base positiva é mostrada como indisponível. Ausência de registros não prova ausência de atividade.

## Executar

Validado com Python 3.14. Recomendado Python 3.12+.

```powershell
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m streamlit run app.py --server.address 127.0.0.1
```

Abra o endereço local exibido no terminal (normalmente http://127.0.0.1:8501).

## Dados e limites de implantação

O banco inicia vazio em `data/operations.sqlite3`, relativo ao projeto. `APP_DB` permite configurar outro caminho. Faça backup com o aplicativo parado. Dados, bancos e ambientes locais estão excluídos do Git. Correções substituem o registro atual; ainda não existe histórico completo de auditoria.

Uso previsto: operador local em dispositivo controlado. Antes de disponibilizar para uma equipe ou pela internet, implementar autenticação, autorização, armazenamento persistente gerenciado e política de backup/retenção. Não há confirmação de implantação em produção.

Implementação local de gestão de oficinas e comparação de arquivos. A geração por IA ainda não está integrada. Resultados manuais ou de IA externa revisada são enviados pelo facilitador. Não mede autoestima nem resultados psicológicos. Não há vínculo institucional ou implantação confirmada nas organizações mencionadas no README original.

## Telas reais da implementação

Capturas com dados **fictícios** do modo demonstração:

![Painel desktop](docs/screenshots/dashboard-desktop.png)

![Registro e correção](docs/screenshots/registro-desktop.png)

[Painel no celular](docs/screenshots/dashboard-mobile.png)

## Verificação

```powershell
.venv/Scripts/python -m pip install -r requirements-dev.txt
.venv/Scripts/python -m pytest -q
```

Testes de persistência, reenvio, correção, atomicidade de lote, valores não finitos, datas futuras, fórmulas de métricas, exportação CSV e fluxo Streamlit. No atelier, também validação e armazenamento de imagens. Testes usam banco temporário.

## Desenhos

Após salvar uma atividade, selecione-a e envie original/resultado. Exige confirmação de autorização do facilitador; use códigos de oficina e não nomes de crianças. PNG/JPEG até 8 MB e 20 megapixels, normalizados para JPEG de até 1600 px, com metadados removidos. Imagens ficam no SQLite e não são enviadas a provedores externos. O CSV exporta metadados de atividades, não as imagens. O status de devolução é declaração do operador e pode ser registrado sem arquivo digital.
