# Transitous, a ContextSprite plugin

Routes by car, bike, foot and public transport, and the position of a
place by its name, from [Transitous](https://transitous.org), a
community-run service that needs no account. It keeps nothing: it offers
two tools, `route` and `find`, to the assistants and workflows the person
shares it with. The places asked about are all that leaves the box.

Transitous is run by volunteers. This plugin asks it only when asked, says
who is asking, and names it as the source in every answer.

Car times from Transitous are without traffic and run short in towns, so
they are multiplied by a setting (1.3 unless changed). A car route comes
with the line it follows, which a traffic plugin can look delays up on.

A plugin is a WebAssembly component plus a manifest. The box runs it in a
sandbox: it reaches only the servers its manifest names, through the box.
The interface it is built against is in `wit/host.wit`, copied from
[contextsprite/hub](https://github.com/contextsprite/hub).

    cargo test          # reading what Transitous answers, natively
    rustup target add wasm32-wasip2
    ./build.sh          # out/transitous.wasm, out/transitous.json

A tag `vX.Y.Z` matching the manifest's version makes a release with both
files and their checksums. A box installs the release the hub's index pins.
