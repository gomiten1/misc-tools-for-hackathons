# Web3

Fecha de verificación: 2026-12-20. Lo marcado "verificar" no se pudo confirmar; faucets y límites cambian seguido.

## Cuándo elegir esto

- El track o el sponsor pide contratos, wallets, tokens/NFT o identidad on-chain.
- Hay algo que de verdad gana con ser verificable o sin custodio (votos, escrow, trazabilidad). Si una base de datos lo resuelve, el jurado lo notará.
- Todo en testnet: cero dinero real. Nunca uses una wallet con fondos reales en el hackathon.

## Stack (todo gratis)

| Capa | Elige | Nota |
|---|---|---|
| Contratos EVM | [Foundry](https://book.getfoundry.sh/) (rápido, tests en Solidity) o [Hardhat](https://hardhat.org/docs) (JS/TS) | Elige uno; si el equipo sabe JS, Hardhat |
| Plantillas seguras | [OpenZeppelin Contracts](https://docs.openzeppelin.com/contracts) | No escribas ERC-20/721 desde cero |
| Testnet EVM | Sepolia (verificar que siga vigente; hay rumores de relevo) y la testnet del sponsor/L2 (Base Sepolia, etc.) | Usa la que pida el sponsor |
| Faucets | [Google Cloud Web3 faucet](https://cloud.google.com/application/web3/faucet), [Alchemy faucet](https://www.alchemy.com/faucets/ethereum-sepolia) | Aprox. 0.05-0.1 ETH por día; requisitos varían (verificar) |
| RPC gratis | Alchemy, Infura, QuickNode (planes free, verificar cuotas), RPC público del chain | Crea las keys antes del hackathon; ver [freeTiers](../../core/freeTiers.md) |
| Front + wallet | [wagmi](https://wagmi.sh/) + [viem](https://viem.sh/) + [RainbowKit](https://www.rainbowkit.com/) | Conexión a MetaMask/WalletConnect |
| Todo en uno | [thirdweb](https://thirdweb.com/) (SDK, wallets, deploy; tier gratis, verificar) | Atajo si hay poco tiempo |
| WalletConnect | Necesita un projectId gratis de [Reown](https://reown.com/) (verificar) | Sin él, QR no funciona |
| Solana | [Anchor](https://www.anchor-lang.com/) + devnet | Faucet: [faucet.solana.com](https://faucet.solana.com/) (unas 2 solicitudes cada 8 h, verificar); el RPC público ya no da airdrops |
| Explorer | Etherscan Sepolia, Solana Explorer (devnet) | Verifica el contrato para que el juez lo lea |
| Front deploy | Vercel ([quickDeploy](../../core/deploy/quickDeploy.md)) | Variables `NEXT_PUBLIC_*` en el panel |
| Almacenamiento | IPFS vía [Pinata](https://pinata.cloud/) free (verificar) | Para metadata de NFT |

## Flujo mínimo EVM

```bash
# Foundry
forge init miProyecto && cd miProyecto
forge test
forge create src/Counter.sol:Counter --rpc-url $SEPOLIA_RPC --private-key $DEPLOYER_KEY
```

```ts
// wagmi: leer un contrato
const { data } = useReadContract({ address, abi, functionName: 'number' })
```

La clave privada va en `.env` (en `.gitignore`), solo wallet de pruebas.

## Plan de las primeras 2 horas

Tiempos generales: [timeline](../../core/method/timeline.md).

| Min | Qué |
|---|---|
| 0-20 | Decide qué va on-chain (lo mínimo: estado + 2-3 funciones) y qué queda off-chain |
| 20-45 | Wallet de pruebas por persona, faucets pedidos (puede tardar), RPC key, repo |
| 45-80 | Contrato mínimo + tests + deploy a testnet. Guarda la dirección y el ABI |
| 80-120 | Front con conexión de wallet que lee y escribe una función. Deploy en Vercel |

## Trampas

- Faucets con límite diario y a veces piden saldo previo en mainnet: pide ETH temprano y entre varios del equipo.
- Red equivocada en la wallet: el front debe pedir `switchChain` a la testnet.
- Clave privada subida a GitHub: bots la drenan en segundos (aunque sea testnet, pierdes la cuenta). Usa `.env`.
- Gas y confirmaciones lentas en vivo: precarga transacciones del demo o muestra un tx hash ya confirmado.
- Contratos sin tests ni verificación en el explorer: el juez no confía.
- RPC público saturado: ten dos URLs de respaldo.
- Mucha blockchain, poco producto: la UX (login, estado de la tx) es lo que se ve en el demo.
- Demo día: video de respaldo de la transacción completa.

## Links

- [Foundry book](https://book.getfoundry.sh/)
- [Hardhat docs](https://hardhat.org/docs)
- [wagmi](https://wagmi.sh/)
- [Solana: airdrops y faucets](https://solana.com/developers/cookbook/development/airdrops-and-faucets)
- [OpenZeppelin Wizard](https://wizard.openzeppelin.com/)

Sin probar: contenido investigado, no ejecutado.
