# Corte Final

Calculadora de aproveitamento de folhas gráficas para Android.

Baixe a versão mais recente em [Releases](https://github.com/Hanchark/corte-final/releases/latest).

Ideias: Hanchark · Desenvolvimento: Grok Bot

---

# Corte Final

Calculadora de aproveitamento de corte para Android, pensada para sacolas e caixas. Informe o **corte inicial** (o tamanho sugerido na ordem de serviço) e o **corte final** (o tamanho da peça); o app mostra quantas peças cabem, o aproveitamento, a sobra e um desenho do layout.

Os cortes finais ficam salvos por código (Sacola 10, Caixa 20, etc.). Ao escolher um código, o app preenche as medidas. O catálogo pode ser exportado e importado num arquivo JSON local, pelo seletor de arquivos do Android — sem nuvem.

Funciona 100% offline. Não precisa de internet, conta nem armazenamento na nuvem.

- Pacote: `app.corte` (atualiza por cima da 1.0)
- Versão: 1.3.3 (versionCode 7)
- Idioma: português brasileiro
- Tamanho da letra: botão **Aa** no topo, com quatro tamanhos (o escolhido fica salvo no aparelho)

## O que mudou na 1.3

- **+ Nova sacola / + Nova caixa** na lista de produtos salvos, com um formulário na tela para gravar um código novo (ou atualizar um já existente, pedindo confirmação).
- Os botões **Salvar sacola**, **Salvar caixa** e **Registrar serviço** ficam logo abaixo das medidas do corte final, para não esconder atrás da barra de navegação.
- Cada item de **Serviços recentes** tem **Excluir**, e há **Limpar histórico**. As confirmações são feitas no próprio app (não usam `window.confirm`, que o WebView do Android costuma ignorar).
- A data da ordem de serviço abre sempre no dia de hoje, no fuso do aparelho (não em UTC).

## O que mudou na 1.3.3

- Camada monochrome do ícone temático refeita: a pilha de folhas e a palete cabem na zona segura (círculo 66%), com vãos entre as folhas e os pés da palete — deixa de ser um blob recortado no MIUI.

## O que mudou na 1.3.2

- Ícone do aplicativo na variante C: a mesma pilha de folhas na palete, agora maior, sobre fundo areia `#E8DCC8` que preenche o quadrado inteiro (acaba com o quadrado preto no MIUI).

## O que mudou na 1.3.1

- Novo ícone do aplicativo: uma pilha de folhas de vidro fosco sobre uma palete (sem tesoura), no tema escuro do Corte Final.

## Chave de assinatura

O APK de release é assinado com `keystore/corte-release.jks` (alias `corte`). A senha fica em `keystore/keystore.properties`, que **não entra no git**. Há uma cópia de segurança em `/home/box/keystore-backups/corte/`.

Guarde essa chave: atualizações no mesmo aparelho só instalam por cima se a assinatura for a mesma.

## Como gerar o APK

```bash
export JAVA_HOME=/home/box/jdk21
./gradlew :app:assembleRelease
# o APK assinado sai em app/build/outputs/apk/release/ e é copiado para corte.apk
```

O HTML original (versão web) está em `web/original.html`. A versão do app está em `app/src/main/assets/index.html`.
