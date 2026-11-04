# chatgpt-desktop-autoupdate

Pacote Arch/AUR do aplicativo ChatGPT para Linux (preview) x86_64 com
atualização automática diretamente do repositório oficial da OpenAI. Não é um
pacote oficial da OpenAI.

## instalar e abrir

```sh
makepkg -si
```

A instalação pelo pacman entrega o aplicativo completo, o ícone, o arquivo
`.desktop`, os metadados AppStream e a atualização automática configurada.
Depois, abra ChatGPT no menu ou execute `chatgpt`. **A primeira abertura não pede
sudo/Polkit, não configura serviços e não baixa o aplicativo.** Não execute o
aplicativo como root.

O instalador usa os privilégios que o pacman já possui para:

1. Criar a conta de sistema sem login `chatgpt-autoupdate`.
2. Preparar `/var/lib/chatgpt-desktop-autoupdate`, a trava e o link para o
   aplicativo incluído no pacote.
3. Habilitar e iniciar o timer do sistema. Em uma instalação offline/chroot,
   habilita o timer para o próximo boot.

Não escolhe um usuário de desktop, não depende de `SUDO_USER` e não exige uma
sessão systemd de usuário. Os downloads agendados rodam como `chatgpt-autoupdate`,
**não como root**. Usuários de desktop podem executar o aplicativo, mas não
modificar os binários compartilhados. Conversas, configurações e projetos locais
continuam nos diretórios pessoais do aplicativo, sem alterações pelo instalador
ou atualizador.

O script oficial de instalação da OpenAI para Arch adiciona um repositório
`pacman` em `/etc/pacman.conf`. Este pacote **não** altera o `pacman.conf` nem o
keyring do sistema: ele mantém as releases em `/var/lib` e nunca substitui
arquivos controlados pelo pacman.

## versão inicial e integridade

Cada build consulta a `InRelease` assinada de
`https://persistent.oaistatic.com/codex-app-prod/linux/deb`, verifica a assinatura
com a chave pública fixada no pacote e só então aceita o índice `Packages`.
Chave esperada:

```
3BFA 0E4A E8B8 CC16 A2D9  BA68 4A3B 4A56 6C46 60E4
Codex Linux Repository
```

O índice precisa corresponder ao SHA-256 e ao tamanho publicados na `InRelease`.
O `.deb` baixado é validado pelo SHA-256 e pelo tamanho declarados no índice
antes da extração. O `.deb` é um arquivo `ar`; apenas o membro `data.tar.*` é
extraído, com `tarfile` e o filtro de dados do Python, que recusa caminhos
absolutos, membros fora do destino e links que escapam da release.

Erros de rede, assinatura, integridade ou extração interrompem o build: não
geram um pacote sem aplicativo. O mesmo código de verificação é usado nas
atualizações. Se o índice publicado regredir para uma versão anterior à
instalada, o atualizador mantém a versão mais nova.

A receita não fixa a versão do aplicativo. Os hashes dos scripts e da chave
local continuam em `sha256sums`. Dois builds da mesma revisão podem incluir
versões diferentes do ChatGPT. Um pacote binário reutilizado do cache contém a
versão do seu build, não necessariamente a mais recente no momento da instalação.
Para reconstruir consultando a versão atual:

```sh
makepkg --cleanbuild --force
```

Não use `--noextract` nessa reconstrução: ele pula `prepare()`, que consulta a
OpenAI. A revisão `1.0-1` identifica este empacotamento, não a versão do
aplicativo.

O pacman controla a release inicial em
`/usr/lib/chatgpt-desktop-autoupdate/release-<versão>` e o link `bundled`.
As versões posteriores ficam em `/var/lib/chatgpt-desktop-autoupdate` e não são
controladas nem revertidas pelo pacman. As dependências do aplicativo ainda
podem exigir manutenção do pacote quando a OpenAI mudar seus requisitos.

## atualização automática

- O timer do sistema verifica às 00h e 12h, com atraso aleatório de até 15 minutos.
  `Persistent=true` recupera verificações perdidas enquanto o sistema estava desligado.
- A versão incluída no pacote não é baixada de novo se ainda for a atual.
- A troca do link `current` é atômica. Falhas de download, assinatura ou
  integridade preservam a release atual.
- O atualizador e o lançador compartilham uma trava. Novas aberturas aguardam
  uma atualização em andamento; a trava é liberada logo após o início do
  aplicativo, então uma sessão aberta não bloqueia verificações futuras.
- Não reinicia janelas. A limpeza considera processos de todos os usuários;
  quando não pode descartar um aplicativo em execução, conserva as releases antigas.
- Downloads temporários interrompidos são removidos na próxima verificação.
- O serviço só pode escrever no seu diretório de estado e não acessa as pastas pessoais.

Operação administrativa opcional; nenhum destes comandos é necessário para abrir o aplicativo:

```sh
systemctl list-timers chatgpt-desktop-update.timer
journalctl -u chatgpt-desktop-update.service
sudo systemctl start chatgpt-desktop-update.service         # verificar agora
sudo systemctl disable --now chatgpt-desktop-update.timer   # desativar automação
```

## particularidades do ChatGPT no Linux

- O aplicativo Linux é preview e **não se atualiza sozinho**; a OpenAI publica
  pacotes `.deb`, `.rpm` e um repositório `pacman`. Este pacote reproduz o fluxo
  de pacotes com uma conta de serviço sem privilégios.
- Computer Use ainda não está disponível no Linux; Wayland nativo é experimental
  e usa XWayland quando disponível. Para forçar Wayland:
  `chatgpt --ozone-platform=wayland`.
- O perfil AppArmor do `.deb` existe para a restrição de user namespaces do
  Ubuntu 24.04+. O Arch não aplica essa restrição por padrão, e o pacote não
  instala o perfil.
- `org.freedesktop.secrets` (gnome-keyring/kwallet) é opcional; sem ele o
  aplicativo usa o armazenamento seguro que estiver disponível.

## desinstalar

Feche o aplicativo e execute:

```sh
sudo pacman -R chatgpt-desktop-autoupdate
```

A desinstalação desabilita o timer, para o serviço e remove
`/var/lib/chatgpt-desktop-autoupdate`, a marca persistente do timer, a conta
`chatgpt-autoupdate` e seu grupo. Os arquivos empacotados são removidos pelo
pacman. Não guarde projetos nesses diretórios de binários descartáveis.
Conversas, configurações e projetos pessoais são preservados.

## verificação e publicação

O `check()` executa testes sem rede de assinatura, índice, integridade, extração
segura, troca atômica, proteção de releases em execução e lançamento sem
preparação privilegiada. Os testes geram um repositório apt e um `.deb`
sintéticos, assinam com uma chave efêmera e passam pelo mesmo caminho de código
usado em produção. A chave fixada no pacote também é conferida por fingerprint.

O AUR recebe `PKGBUILD`, `.SRCINFO`, a chave pública e os arquivos locais, não
os arquivos `.pkg.tar.zst`. Compilar não publica nem envia nada ao AUR.
O copyright da OpenAI acompanha o aplicativo e é instalado em
`/usr/share/licenses/chatgpt-desktop-autoupdate/copyright`.
A licença 0BSD aplica-se apenas aos scripts e arquivos deste projeto.

Referências: [aplicativo ChatGPT para Linux](https://learn.chatgpt.com/docs/linux/linux-app),
[regras de empacotamento](https://wiki.archlinux.org/title/Arch_package_guidelines) e
[envio ao AUR](https://wiki.archlinux.org/title/AUR_submission_guidelines).
