# JavaScript examples

Needs Node.js 22 or later. There is no package to install.

```sh
cp ../.env.example ../.env       # then paste your key in it
node examples/quickstart.js
node examples/process_file.js contract.pdf masked.pdf
```

`vkob.js` is the small client that every example uses: `call()` for texts, `sendFile()` for files. It runs on a server, never in a web page, where anyone could read your key.
