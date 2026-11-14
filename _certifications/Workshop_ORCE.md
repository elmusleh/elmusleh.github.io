
Topic: Eclipse XFSC Orchestration Engine (which uses Node-RED underlyingly for its low-code canvas)

repo: https://github.com/eclipse-xfsc/orchestration-engine
# goal
Learn FAP
make one
Customize it



https://hub.facis.cloud/mohammad-admin/#flow/facis_onboarding_tab
https://hub.facis.cloud/mohammad-fap/partnerOnboarding/ 
https://www.facis.eu/event/facis-connect-2026/#agendaBased on the context you provided, **FAP** stands for **Federated Authorization Platform** (or a very closely related variation like *Federated Access Platform/Protocol*), typically used in modern decentralized identity and Gaia-X/SSI (Self-Sovereign Identity) ecosystems.

It is designed to handle trust, identity, and compliance between independent, federated partners without relying on a single central authority.

Here is a breakdown of what those specific components in your snippet mean:

---

### 1. FAP: Partner Onboarding (The 6-Step ORCE Flow)
This implementation automates how a new organization or "partner" safely joins the federated network. It uses an **ORCE** (Onboarding, Registration, Compliance, and Enrollment) workflow, which breaks down into these key technical steps:

* **Certificate Verification:** Validating the partner’s traditional cryptographic certificates (like X.509) to ensure they are a legitimate, legally registered entity.
* **DID Creation (Decentralized Identifier):** Generating a unique, verifiable, and permanent identifier for the partner on a distributed ledger or network. Unlike a username or email, DIDs are entirely owned and controlled by the entity itself.
* **VC Issuance (Verifiable Credentials):** Issuing digital, tamper-evident "badges" or certificates to the partner (e.g., proving they meet certain security standards, industry compliance, or specific roles).
* **VP Generation & Compliance Validation (Verifiable Presentation):** The partner packages their VCs into a "Presentation" to prove their compliance to the network. The FAP automatically validates this package to grant access.

---

### 2. FAP: Decentralized Catalogue Management
Once partners are onboarded, they need to share and discover services, data, or APIs across different organizations.

Instead of a single, centralized app store or registry, FAP enables **federated cross-catalogue discovery**. This means Partner A can securely search through Partner B’s service catalogue directly, with the system automatically verifying that Partner A has the correct permissions and credentials to even see or request those services.

### Why is this used?
This architecture is standard in modern data spaces (like **Gaia-X** or the **International Data Spaces Association - IDSA**). It allows massive enterprises, supply chains, or government entities to securely share data and collaborate while maintaining absolute control over their own identity and infrastructure.

---

**[USER]**

give a use case of a FAP?

---

**[ASSISTANT]**

To see how a **FAP (Federation Architecture Pattern)** works in the real world, look at the **Aviation and Aerospace Supply Chain**—a major use case for the open-source **Eclipse XFSC (Cross Federation Services Components) / FACIS** project.

In aviation, dozens of independent companies (aircraft manufacturers, tier-1 component suppliers, maintenance facilities, and software providers) must share data securely without a single tech giant owning the entire cloud infrastructure. They rely on "Federated Services" to maintain data sovereignty.

---

## Use Case: Automated, Trusted Parts Maintenance Verification

Imagine an airline needs to instantly verify that a critical replacement part (like an engine turbine blade) from a new sub-contractor complies with European aviation safety regulations.

Instead of waiting weeks for manual legal audits, paperwork, and API access setup, the companies use a sequence of automated FAPs orchestrated by an **ORCE** (Orchestration Engine) flow.

### Step 1: Onboarding the Supplier (FAP 1: Partner Onboarding)
The new sub-contractor triggers the automated **6-step ORCE flow** to join the aviation data space:
1. **Upload Certificates:** The supplier uploads their eIDAS or corporate cryptographic X.509 certificates.
2. **Automated Verification:** The engine instantly verifies the authenticity of their corporate registry data.
3. **DID Creation:** A Decentralized Identifier (`did:ion:...`) is minted, giving the supplier a tamper-proof digital identity they entirely control.
4. **VC Issuance:** The federation issues them a **Verifiable Credential (VC)** certifying them as an "Approved European Aerospace Supplier."
5. **Compliance Check:** The engine packages this into a Verifiable Presentation (VP) and cross-checks it against Gaia-X compliance trust framework rules.
6. **Active Enrollment:** The supplier is successfully onboarded into the federation registry.

### Step 2: Publishing the Part Data (FAP 2: Decentralized Catalogue Management)
Once onboarded, the supplier wants to make the digital twin data of their turbine blades discoverable:
* They list the data asset in their own **local catalogue**.
* The **FAP 2 Harvester** securely maps, transforms, and syncs this metadata to the federated cross-catalogue index.
* Because it is federated, the data itself stays on the supplier's servers, but the *existence* of the part is now discoverable by the airline.

### Step 3: Secure Data Exchange & Inspection
The airline searches the federated catalogue, discovers the turbine blade, and requests its manufacturing telemetry data:
* The airline's system automatically requests the supplier's **Participant Credential**.
* The supplier's platform presents its cryptographically signed VC (generated back in Step 1).
* The airline's system validates the VC instantly, completely bypassing the need for a central clearinghouse.
* The telemetry data is streamed directly from the supplier to the airline securely.

---

> **The Takeaway:** By using these standardized FAP blueprints, the aerospace ecosystem eliminates manual onboarding friction, ensures strict regulatory compliance through cryptography rather than paperwork, and prevents any single company from controlling the data space.

<FollowUp label="Want to look closer at how the ORCE flow manages the state of these credentials?" query="How does the ORCE orchestration engine manage and track the state of VCs and VPs during an asynchronous onboarding flow?"/>

---

**[USER]**

Can you explain this repo.
https://github.com/eclipse-xfsc/orchestration-engine

---

**[ASSISTANT]**

The **`eclipse-xfsc/orchestration-engine`** repository houses **ORCE** (Orchestration Engine), a critical low-code tool developed under the Eclipse Cross Federation Services Components (XFSC) umbrella.

Its primary purpose is to automate and coordinate complex, event-driven workflows—such as the **6-step partner onboarding flow**—within decentralized, sovereign data ecosystems like **Gaia-X**.

---

### What it actually is: A Node-RED Fork
Architecturally, ORCE is a **hard fork of Node-RED**, the widely-used, flow-based visual programming tool built on Node.js.

Instead of rewriting an orchestration engine from scratch, the XFSC team took Node-RED's core graphical UI and asynchronous, event-driven engine and heavily customized it to fit the security, cryptographic, and architectural requirements of Self-Sovereign Identity (SSI) and data space compliance.

### Key Customizations & Enhancements
The repository builds upon standard Node-RED functionality with several key components optimized for the XFSC Toolbox:

* **Specialized Crypto and SSI Nodes:** It includes bespoke, pre-built nodes designed to handle decentralized identity tasks out-of-the-box (e.g., interacting with DID Registries, evaluating trust frameworks, checking schema rules, and parsing cryptographic proofs).
* **Automated GUI Generator:** It features a specialized GUI generator capable of reading and rendering UI components dynamically using structural JSON data. This is heavily utilized during onboarding when a partner needs to dynamically fill out form attributes requested by a particular Verifiable Credential schema.
* **Asynchronous Webhook & Event Integration:** Enhanced application networking capabilities designed specifically to handle complex, long-running, asynchronous B2B communication patterns across distinct cloud boundaries.

---

### How It Fits into the Ecosystem
In a federated data space, you cannot hardcode a registration flow because every federation has different governance requirements, root-of-trust rules, and legal frameworks.

ORCE acts as the flexible "glue." A DevOps or security engineer can log into the visual workspace, drag-and-drop nodes, and wire together an entirely custom onboarding, accreditation, or cross-catalogue data-sharing policy without writing thousands of lines of custom microservice code.

```
[Incoming Partner Request]
         │
         ▼
 ┌────────────────────────────────────────────────────────┐
 │                   ORCE Workspace                       │
 │  ┌────────────────┐     ┌──────────────┐     ┌──────┐  │
 │  │ Verify Certs   │────>│ Generate DID │────>│ ...  │  │
 │  └────────────────┘     └──────────────┘     └──────┘  │
 └────────────────────────────────────────────────────────┘
         │
         ▼
[Compliant Active Enrollment]
```

### Running the Repository
Because it is built on top of Node-RED, running it locally follows a standard Node/Docker setup. It exposes the editor interface on port `1880` and the API gateway channels on port `8080`.

**Via Docker:**
```bash
docker pull ecofacis/xfsc-orce:2.0.13
docker run -d -p 1880:1880 -p 8080:8080 ecofacis/xfsc-orce:2.0.13
```

**Via Source (npm):**
```bash
git clone https://github.com/eclipse-xfsc/orchestration-engine.git
cd orchestration-engine/
npm install
npm run build
npm start
```

Once running, navigating to `http://localhost:1880` opens up the low-code drag-and-drop workspace where you can build and test asynchronous federation workflows.

---

**[USER]**

What is catalog in the concept, like the flow contains a catalog.

---

**[ASSISTANT]**

In this decentralized architecture, a **Catalog** is not a generic database or a simple online shop. It is a secure, cryptographically verifiable registry of **"Self-Descriptions"** that advertise what services, data nodes, or infrastructure assets are available within the federation.

Think of it as a decentralized Yellow Pages for a data space. Instead of a tech giant hosting all the listings on a single cloud server, every Participant hosts their own local catalog or synchronizes with a Federated Catalog service.

---

## What actually lives inside a Catalog?

A catalog contains structured data blocks called **Self-Descriptions (SDs)**. Every asset in the data space must describe itself using a highly specific JSON-LD format.

As shown in the architectural conceptual model below, a **Provider** publishes a **Service Instance**, which contains these self-descriptions alongside explicit **access rights and usage policies**:

<Image alt="Gaia-X Conceptual Model showing how Providers offer Service Instances containing self-descriptions, access rights, and usage policies to Consumers through Federation Services" caption="Gaia-X Conceptual Model for Federated Services" src="https://docs.gaia-x.eu/technical-committee/architecture-document/22.10/figures/GAIA-X_models-Main.png"/>
https://docs.gaia-x.eu/technical-committee/architecture-document/22.10/conceptual_model/

If a partner wants to list a dataset or an IoT edge capability in the catalog, their Self-Description will explicitly declare:
1. **The Asset Metadata:** What is this? (e.g., *"Automotive Predictive Maintenance Telemetry Data"*).
2. **The Endpoint:** Where is it? (e.g., a secure REST API URL or an MQTT broker address).
3. **Usage Policies (ODRL):** What are the rules? (e.g., *"Can only be accessed by European entities"* or *"Data must be deleted 48 hours after transfer"*).
4. **Cryptographic Proofs:** Who signs this? A Verifiable Presentation linking the asset back to the Provider’s Decentralized Identifier (DID), proving it hasn't been tampered with.

---

## How the Catalog Flow Works in the Engine

When a flow in an orchestration engine like ORCE involves "Catalog Management," it typically executes a pipeline that handles three key stages:

### 1. Publishing & Validation
A provider submits a new data offering to the catalog. The engine intercepts this and validates it:
* It checks if the schema matches the federation's rules.
* It verifies the provider's DID and active Verifiable Credentials to ensure they are an authorized participant.
* If valid, the Self-Description is signed and committed to the catalog registry.

### 2. Federated Search & Discovery
When a consumer wants to find a service, they do not pull a massive global database. Instead, the engine handles a **federated cross-catalogue discovery query**:
* The consumer sends a search request (e.g., *"Find me high-resolution weather data for Baden-Württemberg"*).
* The Catalog component routes the query across the network to local catalogs hosted by various trusted providers.
* It aggregates the matching Self-Descriptions and returns them to the consumer.

### 3. Contract Negotation Setup
The catalog listing acts as the starting point for actual data exchange. Because the catalog holds the explicit **usage policies and access rights**, the orchestration engine can immediately read those policies from the search result and launch an automated contract negotiation flow between the consumer and provider.

---

**[USER]**

tell me more about the "ORCE" Flow and platform and more about this organization.

```
Christian Schmitz, Technical Lead, FACIS, and
Hossein Rafieekhah, Lead of Work Package Federation Architecture Patterns (FAPs), FACIS
```

---

**[ASSISTANT]**

The names you mentioned bring us straight to the driving leadership behind this ecosystem. **Christian Schmitz** (Technical Lead) and **Hossein Rafieekhah** (Work Package Lead for FAPs) are the key architects steering **FACIS** and the **ORCE** implementation.

---

## 1. The Organization: What is FACIS?
**FACIS** stands for **Federation Architecture for Composition Infrastructure Services**. It is a major open-source initiative funded under Europe’s **IPCEI-CIS** (Important Projects of Common European Interest – Cloud Infrastructure and Services) program.

FACIS is developed under the umbrella of the **Eclipse XFSC (Cross Federation Services Components)** project.

* **The Mission:** FACIS isn’t a single piece of software; it is a collaborative project designed to provide an open-source "toolbox" for building a truly European, multi-provider sovereign cloud-edge continuum. It gives industries the practical blueprints and tools to build data spaces (like Gaia-X) without becoming dependent on giant, non-European cloud monoliths.
* **The Community:** Led by tech associations (such as *eco – Association of the Internet Industry*) and industry leaders, it brings together open-source developers, cloud architects, and policy experts to merge code development with legal compliance.

---

## 2. The Strategy: What are FAPs?
As the Lead of the Work Package, **Hossein Rafieekhah** oversees **Federation Architecture Patterns (FAPs)**.

FAPs are standardized, reusable technical blueprints—essentially "puzzle manuals" or architectural design templates—that solve specific cross-company collaboration problems. Instead of every engineering team reinventing how to securely share data or verify an identity, FACIS provides hardened, ready-made FAP repositories:

| Blueprint | Focus |
| :--- | :--- |
| **FAP 1** | **Partner Onboarding:** Standardizes identity validation, DID creation, and trust verification. |
| **FAP 2** | **Decentralized Catalogue Management:** Handles metadata, discovery, and secure asset cross-searching. |
| **FAP 3** | **IoT & AI Pipelines:** Governs streaming sensor data and analytics across secure borders. |
| **FAP 4** | **Principal Credential Issuance:** Helps organizations safely issue secure digital employee IDs. |

---

## 3. The Engine: Inside the 6-Step ORCE Onboarding Flow
Under **Christian Schmitz’s** technical leadership, the **ORCE (Orchestration Engine)** acts as the real-time execution engine for these FAPs. When a company wants to execute **FAP 1 (Partner Onboarding)**, ORCE processes a declarative, 6-step declarative pipeline inside its environment:

```
┌────────────────────────────────────────────────────────────────────────┐
│                        6-STEP ORCE ONBOARDING FLOW                     │
├───────┬────────────────────────────────────────────────────────────────┤
│       │ 1. Verify Certificates                                         │
│       │    Validates the partner's X.509/eIDAS corporate certificates.  │
│       ├────────────────────────────────────────────────────────────────┤
│       │ 2. Create DID & Chain Files                                    │
│       │    Mints a sovereign Decentralized Identifier for the entity.  │
│       ├────────────────────────────────────────────────────────────────┤
│       │ 3. Publish & Verify Identity Resources                          │
│       │    Ensures the newly created identity is anchored and valid.   │
│       ├────────────────────────────────────────────────────────────────┤
│       │ 4. Credential IDs & Registry Checks                            │
│       │    Cross-checks schemas against the federation's registries.   │
│       ├────────────────────────────────────────────────────────────────┤
│       │ 5. Issue Verifiable Credentials (VCs)                          │
│       │    Signs digital compliance/role assertions for the partner.   │
│       ├────────────────────────────────────────────────────────────────┤
│       │ 6. Active Enrollment / Compliance Validation                   │
│       │    Partner packages their VCs; network registers them as active.│
└───────┴────────────────────────────────────────────────────────────────┘
```

### How it runs under the hood
ORCE handles this complex, highly asynchronous business logic purely as a **flow-based configuration model** (using its customized Node-RED environment). The engine handles the low-level crypto, asynchronous webhooks, and UI rendering, while developers use simple JSON structures (`flows.full.json`) to define the onboarding steps. This allows an enterprise to modify its trust rules instantly without altering or refactoring underlying microservice code.

---

Watch this [FACIS FAP Overview Video](https://www.youtube.com/watch?v=IDmEjFknLFY) to learn why technical blueprints like FAPs are essential for modern connected ecosystems, cloud-edge environments, and European data space infrastructure.

---

**[USER]**

what is Node-RED flow configuration?

---

**[ASSISTANT]**

In Node-RED (and by extension, the XFSC ORCE engine), a **flow configuration** is the underlying blueprint that defines how data moves, changes, and triggers actions within your application.

Instead of writing hundreds of lines of procedural code to connect APIs, databases, and cryptographic tools, Node-RED allows you to orchestrate them visually.

---

### 1. The Core Concept: Nodes and Wires
A flow configuration is built out of three fundamental pieces:

* **Nodes:** The building blocks. Each node performs a highly specific, black-box function. Some nodes listen for incoming data (like an HTTP webhook or a Kafka event), some transform data (like a JavaScript function node), and others output data (like sending an email or writing to a blockchain).
* **Wires:** The connections between nodes. Wires define the execution path. When a node finishes its job, it passes data along the wire to the next node.
* **The `msg` Object:** The data traveling along the wires is packaged into a standard JavaScript object called `msg` (message). By convention, the actual data payload is stored in `msg.payload`.



---

### 2. Under the Hood: The JSON Blueprint
While you build and interact with a flow using a graphical drag-and-drop workspace, Node-RED does not save your flow as an image.

Everything you draw on the screen is instantly compiled into a standard **JSON array**. This JSON file is the literal "flow configuration." Because it is just text, it can be easily backed up, version-controlled in Git, or shared with others.

Here is a simplified look at what a single node configuration looks like inside that JSON file:

```json
[
  {
    "id": "f56b2a41.12de8",
    "type": "http in",
    "z": "tab_1",
    "name": "Incoming Onboarding Request",
    "url": "/api/onboard",
    "method": "post",
    "wires": [["c89e41b2.77ef8"]]
  }
]
```
* **`id`**: A unique identifier for that specific node.
* **`type`**: Tells the engine what code to execute (in this case, an HTTP input listener).
* **`wires`**: An array of target node IDs. This tells the engine exactly where to route the `msg` object next.

---

### 3. Why It Matters for Platforms Like ORCE
In traditional software development, if an organization wants to change its business logic—for example, switching from verifying an X.509 certificate to verifying a different type of ID—developers have to modify the source code, recompile the application, run tests, and re-deploy a new container.

With Node-RED flow configurations, changing the workflow is drastically simplified:
1. An engineer opens the workspace and drags a new "Verify ID" node onto the canvas.
2. They rewire the connection lines to point to the new node.
3. They click **Deploy**.

Node-RED instantly updates the active JSON configuration in memory and alters the runtime logic on the fly, **without needing to restart the server or rebuild the application container.** This real-time agility is why the XFSC ecosystem chose it to orchestrate complex, rapidly evolving federation architectures.