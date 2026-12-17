# antigravity-autoupdate

Pacote Arch/AUR do Google Antigravity Desktop x86_64 com atualização automática
diretamente do Google. Não é um pacote oficial do Google.

## instalar e abrir

```sh
makepkg -si
```

A instalação pelo pacman entrega o aplicativo completo, o ícone, o atalho de menu
e a atualização automática configurada. Depois, abra **Antigravity** no menu ou
execute `antigravity`. **A primeira abertura não pede sudo/Polkit, não configura
serviços e não baixa o aplicativo.** Não execute como root.

O instalador usa os privilégios que o pacman já possui para:

1. Criar a conta de sistema sem login `antigravity-autoupdate`.
2. Preparar `/var/lib/antigravity-autoupdate`, a trava e o link para o aplicativo
   incluído no pacote.
3. Habilitar e iniciar o timer do sistema. Em uma instalação offline/chroot,
   habilita o timer para o próximo boot.

Os downloads agendados rodam como `antigravity-autoupdate`, **não como root**.
Usuários de desktop podem executar o aplicativo, mas não modificar os binários
compartilhados. Configurações, sessões e plugins continuam individuais em
`~/.config/Antigravity` e `~/.gemini/antigravity`, sem alterações pelo instalador
ou atualizador.

## versão inicial e integridade

Cada build consulta `https://antigravity.google/download/linux`, extrai a URL
oficial `linux-x64/Antigravity.tar.gz` em `storage.googleapis.com`, valida o
tamanho baixado (`Content-Length`) e a extração segura (`filter='data'`) antes de
empacotar. Erros de rede, integridade ou extração interrompem o build. O mesmo
código de verificação é usado nas atualizações.

Para reconstruir consultando a versão atual:

```sh
makepkg --cleanbuild --force
```

## atualização automática

- O timer do sistema verifica às 00h e 12h, com atraso aleatório de até 15 minutos.
  `Persistent=true` recupera verificações perdidas enquanto o sistema estava desligado.
- A versão incluída no pacote não é baixada de novo se ainda for a atual.
- A troca do link `current` é atômica. Falhas de download preservam a release atual.
- O atualizador e o lançador compartilham uma trava (`flock`).
- Não reinicia janelas. A limpeza considera processos de todos os usuários (incluindo
  `antigravity` e `language_server`); quando não pode descartar uma release em uso,
  conserva as releases antigas.
- Downloads temporários interrompidos são removidos na próxima verificação.
- O serviço só pode escrever no seu diretório de estado e não acessa as pastas pessoais.

Operação administrativa opcional:

```sh
systemctl list-timers antigravity-update.timer
journalctl -u antigravity-update.service
sudo systemctl start antigravity-update.service         # verificar agora
sudo systemctl disable --now antigravity-update.timer   # desativar automação
```

## desinstalar

Feche o aplicativo e execute:

```sh
sudo pacman -R antigravity-autoupdate
```

A desinstalação desabilita o timer, para o serviço e remove
`/var/lib/antigravity-autoupdate`, a marca persistente do timer e a conta
`antigravity-autoupdate`. Configurações pessoais em `~/.config/Antigravity` e
`~/.gemini/antigravity` são preservadas.
