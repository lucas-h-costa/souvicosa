# S.O.U. Viçosa

Sistema de Ocorrências Urbanas desenvolvido no SmartCamp 2026. O projeto permite registrar problemas urbanos pelo celular e acompanhar as ocorrências em um painel com mapa e indicadores.

## Visão geral

O S.O.U. Viçosa possui duas interfaces:

- **Interface móvel:** página web para selecionar o tipo de ocorrência, capturar a localização pelo GPS e anexar uma foto como evidência.
- **Painel de monitoramento:** aplicação Streamlit que consulta os registros, exibe os pontos em um mapa e apresenta indicadores por status e categoria.

Os dados são armazenados no Supabase, na tabela `totem_dados`. As imagens são armazenadas no bucket `ocorrencias`.

## Funcionalidades

- Registro de ocorrências usando a localização atual do dispositivo.
- Anexo opcional de evidência fotográfica.
- Identificação automática da localização por GPS.
- Consulta dos registros cadastrados em tempo quase real.
- Atualização automática do painel a cada 5 segundos.
- Mapa interativo com marcadores das ocorrências.
- Seleção de um registro na tabela para centralizar o mapa no local correspondente.
- Contadores de ocorrências abertas, resolvidas e agrupadas por categoria.
- Indicação visual diferente para cada tipo de ocorrência e para ocorrências resolvidas.

## Categorias de ocorrência

| Código | Categoria |
| --- | --- |
| 1 | Buracos |
| 2 | Descarte irregular de resíduos |
| 3 | Falhas de iluminação e sinalização pública |
| 4 | Alagamentos |

## Tecnologias utilizadas

- Python
- Streamlit
- Pandas
- Requests
- Folium
- `streamlit-folium`
- `streamlit-autorefresh`
- HTML, CSS e JavaScript
- Supabase
- QGIS, por meio do projeto `smartcamp.qgz`

## Requisitos

- Python 3.9 ou superior.
- Navegador com suporte à geolocalização para a interface móvel.
- Permissão de acesso à localização do dispositivo.
- Acesso à internet para comunicação com o Supabase e carregamento do mapa.

## Instalação

1. Clone ou baixe este repositório.
2. Abra um terminal na pasta do projeto.
3. Crie e ative um ambiente virtual:

   ```bash
   python -m venv .venv
   ```

   No Windows PowerShell:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

4. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

## Acesso às aplicações

O painel e a interface móvel já estão hospedados e podem ser acessados pelos endereços abaixo:

- **Painel de monitoramento:** [websouvicosa.streamlit.app](https://websouvicosa.streamlit.app/)
- **Interface móvel para registro:** [souvicosa.netlify.app](https://souvicosa.netlify.app/)

A interface móvel utiliza HTTPS, permitindo o uso da geolocalização no navegador após a concessão da permissão de acesso à localização.

Para manutenção ou publicação de uma nova versão do painel, o arquivo `main.py` deve ser executado a partir da raiz do projeto, pois carrega a imagem `logo_sou.png` usando um caminho relativo.

## Estrutura do projeto

```text
.
├── main.py              # Painel Streamlit com mapa e indicadores
├── requirements.txt     # Dependências Python
├── logo_sou.png         # Logo exibida no painel
├── smartcamp.qgz        # Projeto cartográfico do QGIS
└── html/
    └── index.html       # Interface móvel de registro
```

## Integração com o Supabase

O projeto utiliza os seguintes recursos:

- API REST da tabela `totem_dados` para leitura e criação de ocorrências.
- Storage do bucket `ocorrencias` para upload e acesso público às imagens.

Os registros enviados pela interface móvel incluem:

- `latitude`
- `longitude`
- `tipo`
- `lugar`
- `descricao`, usada para armazenar a URL pública da imagem quando houver anexo

O painel também utiliza os campos `id`, `status` e `created_at` para exibição e métricas. Quando alguns campos opcionais não estão presentes na resposta, o painel aplica valores padrão.

### Segurança

Antes de publicar o projeto em produção, mova a URL e a chave do Supabase para variáveis de ambiente ou para os secrets do Streamlit. Também revise as políticas de acesso do Supabase, do Storage e da tabela para limitar operações e evitar exposição indevida de dados.

## Fluxo de uso

1. O cidadão acessa a interface móvel.
2. Seleciona a categoria da ocorrência.
3. Opcionalmente anexa uma foto.
4. Autoriza o acesso à localização.
5. O sistema envia a foto para o Storage e registra a ocorrência na tabela.
6. A equipe acompanha os registros pelo painel Streamlit.
7. O painel atualiza os dados automaticamente e permite localizar cada ocorrência no mapa.

## Contato

**S.O.U. Viçosa**  
E-mail: souvicosa@gmail.com

Desenvolvido no SmartCamp 2026.
