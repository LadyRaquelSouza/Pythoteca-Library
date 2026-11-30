# Publicação autenticada PYTHCAT2

Ferramenta local para preparar a publicação v2; não publica automaticamente, não cria credenciais e não usa segredos no GitHub Actions. Requer Python 3, OpenSSL e Git. Executar em checkout limpo e revisado da Library. O validador completo do leitor e os testes editoriais continuam necessários.

## Chave (uma vez, em ambiente controlado pelo mantenedor)

Em diretório privado fora de qualquer repositório, com backup seguro:

```sh
umask 077
openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:3072 -pkeyopt rsa_keygen_pubexp:65537 -aes-256-cbc -out catalog-private.pem
openssl pkey -in catalog-private.pem -pubout -out catalog-public.pem
openssl pkey -pubin -in catalog-public.pem -outform DER -out catalog-trust.der
sha256sum catalog-trust.der
```

Não enviar a chave privada, senha ou backup ao GitHub ou ao chat. Conferir fingerprint público por canal independente; instalar somente DER público no leitor em reader/src/main/assets/catalog-trust.der. Rotação e revogação exigem política própria.

## Preparação e assinatura

Na raiz da Library, com caminhos reais para a chave privada e pública fora do repositório:

```sh
python3 tools/publication/prepare.py . 1 manifest.bin
openssl dgst -sha256 -sign /caminho/privado/catalog-private.pem -out manifest.sig manifest.bin
openssl dgst -sha256 -verify /caminho/privado/catalog-public.pem -signature manifest.sig manifest.bin
```

Geração 1 apenas para primeira publicação; aumentá-la a cada mudança assinada. Não assinar duas versões diferentes com mesma geração. Revisar arquivos, conferir assinatura e tamanho (60 bytes manifesto, 384 assinatura). Commitar apenas manifesto, assinatura e conteúdo revisado. Após integração desse commit imutável, em outro commit, escrever seu SHA completo minúsculo seguido de LF em publications/current.txt. Não apontar para o commit que contém o próprio ponteiro. Conferir disponibilidade pública e verificação no leitor antes de considerar publicado. Não usar fallback sem assinatura.

O script verifica IDs, identidade, tamanho e hashes dos arquivos do índice; não substitui o parser estrito do aplicativo, auditoria editorial, controle de geração anterior ou revisão de privacidade. Não modificar o conteúdo entre preparação, assinatura e commit. O procedimento não foi executado com chave real.
