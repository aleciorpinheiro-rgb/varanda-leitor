# Leitor digital — Varanda, revista da Marquise

## O que tem na pasta
- `index.html` — o leitor, na identidade da Varanda (pêssego, terracota, Playfair Display). Tem virada de página com som (com botão para desligar), setas, teclado, barra de páginas, zoom com duplo clique, tela cheia, compartilhar, baixar o PDF e código para incorporar em sites.
- `revista.pdf` — a edição. O leitor separa sozinho as páginas duplas e corta as marcas da gráfica, o que dá 68 páginas.
- `capa.jpg` — imagem de 1200×630 que aparece na prévia do link no WhatsApp, Facebook, LinkedIn e X.

## Antes de publicar
1. Depois de publicar, abra `index.html` e troque `SEU-ENDERECO` (2 lugares, no topo) pelo endereço final. Sem isso, a capa não aparece na prévia do link.
2. O PDF tem cerca de 24 MB. Funciona bem, porque o leitor mostra a capa logo e prepara as outras páginas enquanto a pessoa lê. Se der para exportar uma versão "para web", com menos de 10 MB, o celular abre ainda mais rápido.

## Publicar no Google AI Studio
1. Em aistudio.google.com, vá em **Build** e crie um app.
2. Peça ao Gemini: *"Substitua o app por este index.html estático, sem React"* e cole o conteúdo do `index.html`. Envie também o `revista.pdf` e a `capa.jpg` para a raiz do projeto.
3. Clique em **Deploy** (Cloud Run). Você recebe um endereço público.

Se o AI Studio não aceitar o PDF por ser grande, hospede o PDF em outro lugar e abra o leitor com
`https://aleciorpinheiro-rgb.github.io/varanda-leitor/?pdf=https://endereco-do-pdf/revista.pdf`. Esse outro servidor precisa permitir acesso de outros sites (CORS). O Google Drive **não** permite.

Opções mais simples e gratuitas para uma página estática como esta: **Netlify Drop** (app.netlify.com/drop, é só arrastar a pasta), **GitHub Pages** ou **Cloudflare Pages**.

## Usar nas redes sociais
- Instagram e TikTok não mostram um leitor dentro do post. Use o link na bio, no adesivo de link dos stories ou nos destaques.
- No WhatsApp, Facebook, LinkedIn e X o link aparece com a capa.
- Para mandar o leitor já aberto em uma página: `https://aleciorpinheiro-rgb.github.io/varanda-leitor/#p=40`. O número é a página da revista. No botão compartilhar também dá para marcar "Abrir na página atual".

## Incorporar em um site
Clique no botão `< >` do leitor e copie o código. Ele funciona em blocos "HTML personalizado" ou "Incorporar" do WordPress, Wix, Squarespace e Google Sites:

```html
<div style="position:relative;width:100%;aspect-ratio:16/10;max-width:1200px;margin:auto">
  <iframe src="https://aleciorpinheiro-rgb.github.io/varanda-leitor/?embed=1" title="Varanda — revista da Marquise"
    style="position:absolute;inset:0;width:100%;height:100%;border:0"
    allow="fullscreen; clipboard-write" allowfullscreen loading="lazy"></iframe>
</div>
```

## Próximas edições
Publique cada edição com outro nome (ex.: `varanda-02.pdf`) e use `?pdf=varanda-02.pdf` no link, ou mude `PDF_PADRAO` no topo do script do `index.html`. Se o PDF vier sem marcas de corte, mude `CORTE_PT` para `0`.

## Testar no computador
O leitor precisa ser aberto por um servidor, não com duplo clique no arquivo. Na pasta, rode `python -m http.server 8000` e abra http://localhost:8000.
