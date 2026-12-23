<div align="center">

<img src="docs/media/logo.webp" alt="The Nexus Battles VI" width="420" />

# 📋 Nexus Battles VI — Management

**El proceso detrás del juego: 99 historias de usuario, tres equipos y tres sprints.**

<img src="https://img.shields.io/badge/Scrum-3%20sprints-0052CC?style=for-the-badge" alt="Scrum 3 sprints" />
<img src="https://img.shields.io/badge/Historias-99%20cerradas-2EA44F?style=for-the-badge" alt="Historias 99 cerradas" />
<img src="https://img.shields.io/badge/Issues-586-6E40C9?style=for-the-badge&logo=github&logoColor=white" alt="Issues 586" />
<img src="https://img.shields.io/badge/Equipos-3-E0234E?style=for-the-badge" alt="Equipos 3" />
<img src="https://img.shields.io/badge/Licencia-MIT-F2C14E?style=for-the-badge" alt="Licencia MIT" />

<img src="docs/media/metricas.webp" alt="Issues por tipo y trabajo terminado en cada sprint" width="800" />

[🎯 Qué hay aquí](#-qué-hay-aquí) · [📊 Números](#-el-proyecto-en-números) · [🔄 Proceso](#-cómo-trabajamos) · [📚 Épicas](#-las-diez-épicas) · [🔧 Aprendizajes](#-lo-que-aprendimos) · [👥 Equipo](#-equipo) · [🇺🇸 English](#-english)

</div>

---

## 🎯 Qué hay aquí

Aquí no hay código. Está **cómo se decidió, se repartió y se aceptó cada pieza del juego**: el backlog completo, las reglas del equipo y las herramientas que lo vigilaban.

| | |
|---|---|
| 📝 **Issues** | Épicas, historias, tareas y errores, con criterios de aceptación y discusión |
| 📐 [`docs/governance/`](docs/governance/) | Definición de Listo y de Terminado, priorización y métricas |
| 🔒 [`docs/en-011/`](docs/en-011/) | Términos, privacidad y decisiones del Product Owner |
| 🤖 [`.github/scripts/`](.github/scripts/) | Un auditor en Python que revisa la calidad del backlog |

## 📊 El proyecto en números

| | Creadas | Cerradas |
|---|:---:|:---:|
| Épicas | 10 | 10 |
| Historias de usuario | 99 | **99** |
| Habilitadores técnicos | 19 | 19 |
| Tareas | 439 | 439 |
| Errores | 6 | 6 |
| Sin tipo asignado | 13 | 13 |
| **Total** | **586** | **586** |

Cerrado no siempre significa hecho: 28 issues se cerraron como «no planificados» y cada uno conserva su motivo. El cierre final del backlog fue en diciembre de 2026, con el proyecto ya terminado.

Los issues de los 15 repositorios se siguen llevando aquí.

## 🔄 Cómo trabajamos

```mermaid
flowchart LR
  a["Épica"] --> b["Historia<br/>de usuario"] --> c{"¿Lista?<br/>DoR"}
  c -->|"no"| r["Refinamiento"] --> c
  c -->|"sí"| d["Sprint"] --> e["Pull Request<br/>con revisión"] --> f{"¿Terminada?<br/>DoD"}
  f -->|"no"| d
  f -->|"sí"| g["Aceptación<br/>del PO"]
```

- **Un solo backlog.** Los repositorios de código no tenían issues propios: cada Pull Request debía enlazar su historia aquí.
- **Prioridad con números.** Usamos [WSJF](docs/governance/wsjf.md): valor, urgencia y riesgo, divididos entre el tamaño.
- **Terminado significa aceptado.** Un Pull Request no cerraba la historia; la cerraba el Product Owner con evidencia.

| Sprint | Inicio | Historias terminadas |
|---|---|:---:|
| 1 | 17 de agosto de 2026 | 34 |
| 2 | 7 de septiembre de 2026 | 22 |
| 3 | 28 de septiembre de 2026 | 39 |

<sub>Las otras cuatro historias se cerraron sin sprint asignado en el tablero.</sub>

📋 El [tablero del proyecto](https://github.com/users/Dabji/projects/5) conserva estados, sprints, equipos y prioridades. Quién respondía por cada issue está en [asignaciones originales](docs/asignaciones-originales.md).

## 📚 Las diez épicas

| Épica | Dónde se construyó |
|---|---|
| Jugador e inventario | [Player-Inventory](https://github.com/Dabji/Nexus-Battle-Player-Inventory) |
| Administración de productos | [Catalog](https://github.com/Dabji/Nexus-Battle-Catalog) |
| Usuarios y comentarios | [Account](https://github.com/Dabji/Nexus-Battle-Account) · [Community](https://github.com/Dabji/Nexus-Battle-Community) |
| Chatbot | [Chatbot](https://github.com/Dabji/Nexus-Battle-Chatbot) |
| Carro de compras | [Commerce](https://github.com/Dabji/Nexus-Battle-Commerce) |
| Jugar Online | [Combat](https://github.com/Dabji/Nexus-Battle-Combat) |
| Subasta | [Auction](https://github.com/Dabji/Nexus-Battle-Auction) · [Wallet](https://github.com/Dabji/Nexus-Battle-Wallet) |
| Misiones | [Missions](https://github.com/Dabji/Nexus-Battle-Missions) |
| Torneo | [Tournament](https://github.com/Dabji/Nexus-Battle-Tournament) |
| Correo electrónico | [Notifications](https://github.com/Dabji/Nexus-Battle-Notifications) |

## 🔧 Lo que aprendimos

- **Las pruebas verdes no cierran una historia.** Cuatro fallos del inicio de sesión aparecieron al usarlo delante de una persona, y ninguna prueba los había visto.
- **Dos ramas pueden separarse sin avisar.** Durante un sprint, la rama que se desplegaba tenía 74 archivos menos que la de trabajo, y las dos pasaban sus pruebas.
- **Preguntar ahorra más que suponer.** Las dudas de reglas quedaron como preguntas al Product Owner dentro de la propia historia, con su respuesta al lado.

## 📖 Documentación

- [Guía del repositorio](docs/guia-tecnica.md) · [Definition of Ready](docs/governance/definition-of-ready.md) · [Definition of Done](docs/governance/definition-of-done.md)
- [Flujo Scrum](docs/governance/scrum-workflow.md) · [Política del backlog](docs/governance/product-backlog-policy.md) · [Métricas](docs/governance/scrum-metrics-policy.md) · [WSJF](docs/governance/wsjf.md)
- [🎓 Aprende con este repositorio](LEARN.md) · [Cómo contribuir](CONTRIBUTING.md) · [Cambios](CHANGELOG.md)

## 🧩 Parte de Nexus Battles VI

| | Repositorio | Qué hace | Datos / tecnología |
|---|---|---|---|
| 🎮 | [Web](https://github.com/Dabji/Nexus-Battle-Web) | La aplicación: todo lo que ve el jugador | React |
| 🔐 | [Account](https://github.com/Dabji/Nexus-Battle-Account) | Registro, sesión, roles y sanciones | PostgreSQL |
| 🎒 | [Player-Inventory](https://github.com/Dabji/Nexus-Battle-Player-Inventory) | Héroes, equipamiento, cofres e inventario | MongoDB |
| 📚 | [Catalog](https://github.com/Dabji/Nexus-Battle-Catalog) | Productos, habilidades y su administración | MongoDB |
| 🛒 | [Commerce](https://github.com/Dabji/Nexus-Battle-Commerce) | Carrito, pedidos y pago simulado | PostgreSQL |
| ⚔️ | [Combat](https://github.com/Dabji/Nexus-Battle-Combat) | Batallas por turnos, chat e IA de combate | MongoDB |
| 🗺️ | [Missions](https://github.com/Dabji/Nexus-Battle-Missions) | Misiones, dificultades y recompensas | PostgreSQL |
| 🏆 | [Tournament](https://github.com/Dabji/Nexus-Battle-Tournament) | Torneos de doble eliminación | PostgreSQL |
| 🔨 | [Auction](https://github.com/Dabji/Nexus-Battle-Auction) | Subastas, pujas y puja automática | PostgreSQL |
| 💰 | [Wallet](https://github.com/Dabji/Nexus-Battle-Wallet) | Créditos, reservas y apuestas | PostgreSQL |
| 💬 | [Community](https://github.com/Dabji/Nexus-Battle-Community) | Comentarios, reseñas y moderación | PostgreSQL |
| 🔔 | [Notifications](https://github.com/Dabji/Nexus-Battle-Notifications) | Avisos en la campana y correos | MongoDB |
| 🤖 | [Chatbot](https://github.com/Dabji/Nexus-Battle-Chatbot) | Asistente propio en Python, sin LLM | PostgreSQL |
| ☁️ | [Infrastructure](https://github.com/Dabji/Nexus-Battle-Infrastructure) | AWS con Terraform, ADR y despliegue | Terraform |
| 📋 | **Management** ← estás aquí | Backlog, historias de usuario y Scrum | GitHub Projects |

## 👥 Equipo

**Team Alfa**

<table><tr>
<td align="center" width="140"><a href="https://github.com/Dabji"><img src="https://github.com/Dabji.png?size=120" width="64" alt="Dabji" /><br /><sub><b>Dabji</b></sub></a><br /><sub>Scrum Master</sub></td>
<td align="center" width="140"><a href="https://github.com/Richard117297"><img src="https://github.com/Richard117297.png?size=120" width="64" alt="Richard117297" /><br /><sub><b>Richard117297</b></sub></a><br /><sub>Developer</sub></td>
<td align="center" width="140"><a href="https://github.com/juanpa-arenas-upb"><img src="https://github.com/juanpa-arenas-upb.png?size=120" width="64" alt="juanpa-arenas-upb" /><br /><sub><b>juanpa-arenas-upb</b></sub></a><br /><sub>Developer</sub></td>
<td align="center" width="140"><a href="https://github.com/Eraserheavy"><img src="https://github.com/Eraserheavy.png?size=120" width="64" alt="Eraserheavy" /><br /><sub><b>Eraserheavy</b></sub></a><br /><sub>Developer</sub></td>
<td align="center" width="140"><a href="https://github.com/StonksUp"><img src="https://github.com/StonksUp.png?size=120" width="64" alt="StonksUp" /><br /><sub><b>StonksUp</b></sub></a><br /><sub>Developer</sub></td>
<td align="center" width="140"><a href="https://github.com/josemora090525"><img src="https://github.com/josemora090525.png?size=120" width="64" alt="josemora090525" /><br /><sub><b>josemora090525</b></sub></a><br /><sub>Product Owner</sub></td>
</tr></table>

**Team Beta**

<table><tr>
<td align="center" width="140"><a href="https://github.com/Lemoncreamyy"><img src="https://github.com/Lemoncreamyy.png?size=120" width="64" alt="Lemoncreamyy" /><br /><sub><b>Lemoncreamyy</b></sub></a><br /><sub>Developer</sub></td>
<td align="center" width="140"><a href="https://github.com/jhostyn2024"><img src="https://github.com/jhostyn2024.png?size=120" width="64" alt="jhostyn2024" /><br /><sub><b>jhostyn2024</b></sub></a><br /><sub>Developer</sub></td>
<td align="center" width="140"><a href="https://github.com/mateo181230-cmyk"><img src="https://github.com/mateo181230-cmyk.png?size=120" width="64" alt="mateo181230-cmyk" /><br /><sub><b>mateo181230-cmyk</b></sub></a><br /><sub>Product Owner</sub></td>
<td align="center" width="140"><a href="https://github.com/Jalex-2"><img src="https://github.com/Jalex-2.png?size=120" width="64" alt="Jalex-2" /><br /><sub><b>Jalex-2</b></sub></a><br /><sub>Developer</sub></td>
<td align="center" width="140"><a href="https://github.com/krypticslang"><img src="https://github.com/krypticslang.png?size=120" width="64" alt="krypticslang" /><br /><sub><b>krypticslang</b></sub></a><br /><sub>Developer</sub></td>
<td align="center" width="140"><a href="https://github.com/MEDINAX-JUAN"><img src="https://github.com/MEDINAX-JUAN.png?size=120" width="64" alt="MEDINAX-JUAN" /><br /><sub><b>MEDINAX-JUAN</b></sub></a><br /><sub>Scrum Master</sub></td>
</tr></table>

**Team Gama**

<table><tr>
<td align="center" width="140"><a href="https://github.com/STICHWAR"><img src="https://github.com/STICHWAR.png?size=120" width="64" alt="STICHWAR" /><br /><sub><b>STICHWAR</b></sub></a><br /><sub>Developer</sub></td>
<td align="center" width="140"><a href="https://github.com/Santiagovi2006"><img src="https://github.com/Santiagovi2006.png?size=120" width="64" alt="Santiagovi2006" /><br /><sub><b>Santiagovi2006</b></sub></a><br /><sub>Scrum Master</sub></td>
<td align="center" width="140"><a href="https://github.com/GabrielSastoque"><img src="https://github.com/GabrielSastoque.png?size=120" width="64" alt="GabrielSastoque" /><br /><sub><b>GabrielSastoque</b></sub></a><br /><sub>Product Owner</sub></td>
<td align="center" width="140"><a href="https://github.com/guishe2207"><img src="https://github.com/guishe2207.png?size=120" width="64" alt="guishe2207" /><br /><sub><b>guishe2207</b></sub></a><br /><sub>Developer</sub></td>
<td align="center" width="140"><a href="https://github.com/xocamacho"><img src="https://github.com/xocamacho.png?size=120" width="64" alt="xocamacho" /><br /><sub><b>xocamacho</b></sub></a><br /><sub>Developer</sub></td>
<td align="center" width="140"><a href="https://github.com/oscarsantoya"><img src="https://github.com/oscarsantoya.png?size=120" width="64" alt="oscarsantoya" /><br /><sub><b>oscarsantoya</b></sub></a><br /><sub>Developer</sub></td>
</tr></table>

## 📄 Licencia

Código bajo [licencia MIT](LICENSE). Proyecto académico de la Universidad Pontificia Bolivariana (UPB).

---

<div align="center">

## 🇺🇸 English

</div>

**Management** is the process behind Nexus Battles VI: the full backlog, the team's working agreements and the scripts that audited them.

- **586 issues:** 10 epics, 99 user stories, 439 tasks, 19 enablers and 6 bugs. All 99 stories are closed. 28 issues were closed as "not planned", each with its reason.
- **Three teams, three sprints**, from August to October 2026.
- **One backlog for 14 code repositories:** pull requests had to point to their story here.
- **Numbers before opinions:** stories were prioritized with WSJF.

<details>
<summary><b>All 15 repositories</b></summary>

| | Repository | What it does | Data / tech |
|---|---|---|---|
| 🎮 | [Web](https://github.com/Dabji/Nexus-Battle-Web) | The app: everything the player sees | React |
| 🔐 | [Account](https://github.com/Dabji/Nexus-Battle-Account) | Sign-up, sessions, roles and sanctions | PostgreSQL |
| 🎒 | [Player-Inventory](https://github.com/Dabji/Nexus-Battle-Player-Inventory) | Heroes, gear, chests and inventory | MongoDB |
| 📚 | [Catalog](https://github.com/Dabji/Nexus-Battle-Catalog) | Products, skills and their back office | MongoDB |
| 🛒 | [Commerce](https://github.com/Dabji/Nexus-Battle-Commerce) | Cart, orders and simulated checkout | PostgreSQL |
| ⚔️ | [Combat](https://github.com/Dabji/Nexus-Battle-Combat) | Turn-based battles, chat and combat AI | MongoDB |
| 🗺️ | [Missions](https://github.com/Dabji/Nexus-Battle-Missions) | Missions, difficulties and rewards | PostgreSQL |
| 🏆 | [Tournament](https://github.com/Dabji/Nexus-Battle-Tournament) | Double-elimination tournaments | PostgreSQL |
| 🔨 | [Auction](https://github.com/Dabji/Nexus-Battle-Auction) | Auctions, bids and auto-bid | PostgreSQL |
| 💰 | [Wallet](https://github.com/Dabji/Nexus-Battle-Wallet) | Credits, holds and stakes | PostgreSQL |
| 💬 | [Community](https://github.com/Dabji/Nexus-Battle-Community) | Comments, reviews and moderation | PostgreSQL |
| 🔔 | [Notifications](https://github.com/Dabji/Nexus-Battle-Notifications) | In-app alerts and emails | MongoDB |
| 🤖 | [Chatbot](https://github.com/Dabji/Nexus-Battle-Chatbot) | In-house Python assistant, no LLM | PostgreSQL |
| ☁️ | [Infrastructure](https://github.com/Dabji/Nexus-Battle-Infrastructure) | AWS with Terraform, ADRs and deployment | Terraform |
| 📋 | **Management** ← you are here | Backlog, user stories and Scrum | GitHub Projects |

</details>

Code under the [MIT License](LICENSE). Academic project of the Universidad Pontificia Bolivariana (UPB).
