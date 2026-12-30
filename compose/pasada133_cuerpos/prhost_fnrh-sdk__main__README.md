# prhost/fnrh-sdk

SDK PHP para a API FNRH (Ficha Nacional de Registro de Hóspedes) do Ministério do Turismo.

## Instalação local (path repository)

No `composer.json` do projeto:

```json
{
  "repositories": [
    { "type": "path", "url": "./packages/prhost/fnrh-sdk" }
  ],
  "require": {
    "prhost/fnrh-sdk": "@dev"
  }
}
```

## Uso

```php
use Prhost\FnrhSdk\FnrhClient;

$client = new FnrhClient($username, $password, 'homologation'); // ou 'production'
$tipos = $client->dominios()->getTiposDocumento();
```

## Publicação (futuro)

Quando for publicar no Packagist, remover o path repository e usar `"prhost/fnrh-sdk": "^1.0"` (ou a versão publicada).
