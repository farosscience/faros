// PAP-01 (cópia da LTS-01): segunda verificação da rodada do drand, pelo cliente oficial (drand-client, versão fixa
// no package-lock.json). Lê os arquivos brutos já baixados (não busca nada na rede) e usa a API
// pública do cliente: fetchBeacon(client, rodada), que verifica a assinatura BLS contra a chave
// pública da cadeia e confere randomness = SHA-256(assinatura) e o número da rodada.
//
// Uso: node verificar_oficial.mjs <info.json> <rodada.json> <rodada> <chain_hash> <chave_publica>
// Saída: a linha "VALIDO" e código 0, ou "INVALIDO: <motivo>" e código 1.
import { readFileSync } from 'node:fs'
import { fetchBeacon } from 'drand-client'

const [infoArq, rodadaArq, rodadaTxt, chainHash, chave] = process.argv.slice(2)
function falha(motivo) {
  console.log(`INVALIDO: ${motivo}`)
  process.exit(1)
}
if (!chave) falha('argumentos faltando')
const rodada = Number(rodadaTxt)
const info = JSON.parse(readFileSync(infoArq, 'utf8'))
const beacon = JSON.parse(readFileSync(rodadaArq, 'utf8'))

// /info: a resposta da v1 traz `hash`; a da v2, `chain_hash`.
const hashInfo = info.hash ?? info.chain_hash
if (hashInfo !== chainHash) falha('chain hash do /info difere do fixado')
if (info.public_key !== chave) falha('chave pública do /info difere da fixada')
const infoNormal = {
  public_key: info.public_key,
  period: info.period,
  genesis_time: info.genesis_time,
  hash: hashInfo,
  groupHash: info.groupHash ?? info.genesis_seed,
  schemeID: info.schemeID ?? info.scheme,
  metadata: { beaconID: info.metadata?.beaconID ?? info.beacon_id },
}

const cliente = {
  options: { disableBeaconVerification: false, noCache: true },
  chain: () => ({ baseUrl: 'arquivo-local', info: async () => infoNormal }),
  latest: async () => falha('latest não é usado'),
  get: async () => beacon,
}

try {
  const b = await fetchBeacon(cliente, rodada)
  if (b.round !== rodada) falha('rodada diferente')
  console.log('VALIDO')
} catch (e) {
  falha(String(e && e.message ? e.message : e))
}
