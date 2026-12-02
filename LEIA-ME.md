# Leitor digital — Varanda, revista da Marquise

## O que tem na pasta
- `index.html` — o leitor, na identidade da Varanda (pêssego, terracota, Playfair Display). Tem virada de página com som (com botão para desligar), setas, teclado, barra de páginas, zoom com duplo clique, tela cheia, compartilhar, baixar o PDF e código para incorporar em sites.
- `revista.pdf` — a edição. O leitor separa sozinho as páginas duplas e corta as marcas da gráfica, o que dá 68 páginas.
- `capa.jpg` — imagem de 1200×630 que aparece na prévia do link no WhatsApp, Facebook, LinkedIn e X.

## Onde está no ar
- Leitor: https://aleciorpinheiro-rgb.github.io/varanda-leitor/
- Arquivos: https://github.com/aleciorpinheiro-rgb/varanda-leitor (publicado pelo GitHub Pages, gratuito).

## Como atualizar
No GitHub, abra o repositório, clique em **Add file → Upload files** e envie o arquivo novo com o mesmo nome (ex.: `revista.pdf`). Em 1 a 2 minutos o site atualiza sozinho.

O PDF tem cerca de 24 MB, e o GitHub aceita até 25 MB pelo site. O leitor mostra a capa logo e prepara as outras páginas enquanto a pessoa lê. Se der para exportar uma versão "para web", com menos de 10 MB, o celular abre ainda mais rápido.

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
