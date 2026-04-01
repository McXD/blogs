# A Case for Tokenisation: Securities Ownership Dis-intermediation

*The infrastructure of modern securities markets was not designed. It accumulated. Understanding the difference is the first step toward fixing it.*

When an investor buys a share on a public exchange, they reasonably believe they have become a part-owner of a company. In a strict legal sense, they have not. What they have acquired is a contractual entitlement against their broker, who holds an entitlement against a custodian or clearing participant, who holds an entitlement against a central securities depository, whose nominee subsidiary is the entity that actually appears on the company's shareholder register as legal owner. The investor is the beneficial owner. The nominee is the legal owner. These are not the same thing, and the distinction carries real consequences.

## How the Layers Accumulated

In the late 1960s, the New York Stock Exchange was closing on Wednesdays. Not for holidays. For paperwork. Trading volumes had grown beyond what back-office operations could process. Physical share certificates had to be physically delivered between broker vaults within the settlement window. They were being lost, forged, and delayed in volumes that threatened the functioning of the market itself.

The solution was immobilisation. Certificates were deposited into a central vault, eventually institutionalised as the Depository Trust Company, and ownership transfers were recorded as book entries rather than physical deliveries. A nominee entity held the certificates on behalf of all participants; the participants held on behalf of their clients. The paper stopped moving. The market kept functioning.

This was a rational response to a real constraint. The problem is that the constraint was physical, and physical constraints have a way of disappearing through technology, dematerialisation, and digitisation, while the institutional structures built around them persist. Today, physical certificates are largely gone. The nominee layer they were invented to support remains, now enforced not by operational necessity but by exchange listing rules, regulatory convention, and the accumulated economic interests of the intermediaries who inhabit the structure.

## What the Structure Actually Costs

The consequences of holding beneficial rather than legal ownership are not merely theoretical.

**Investors do not appear on the issuer's register.** A company cannot see who its shareholders are. It communicates with the CSD nominee, which communicates with participants, which communicate with clients. This chain degrades the quality of shareholder-issuer engagement and makes direct corporate governance participation structurally difficult for ordinary investors.

**Securities are lent without explicit investor consent.** When shares are held in street name through a broker, the broker typically has contractual latitude to lend those securities into the market. The investor's shares support short-selling activity they may know nothing about. The lending fee accrues to the broker, not the investor. This is legal, disclosed in fine print, and routine. But it is a consequence of not holding legal title.

**Insolvency risk is intermediary risk.** A direct registered shareholder, in a broker insolvency, has a claim on specific property. A beneficial holder has a claim in the queue of the broker's creditors, protected partially by client asset segregation rules but not identically to direct ownership. Regulatory frameworks like SIPC in the United States or client money rules in Hong Kong provide meaningful but imperfect protection precisely because the underlying legal position is weaker than it appears.

**The structure concentrates systemic risk.** A small number of central securities depositories, including DTC in the United States, HKSCC in Hong Kong, and Euroclear and Clearstream for international securities, sit at the apex of the custody chain for the majority of the world's exchange-traded assets. This concentration enables regulatory oversight and operational efficiency, but it also means that the failure or compromise of any one node carries consequences of a scale that the system's designers in the 1960s could not have anticipated.

## The Lock Nobody Talks About

Direct registration, meaning holding legal title in one's own name on the issuer's register, is lawful in virtually every major jurisdiction. The United States has the Direct Registration System. Hong Kong has the Investor Participant account at HKSCC. The legal infrastructure exists and functions.

Yet the overwhelming majority of exchange-traded securities are held through nominees. This is not because investors choose it. It is because **exchanges require it as a condition of trading**.

To execute a trade on a public exchange, securities must be deposited with the designated central securities depository in a form eligible for book-entry transfer. Investors who hold shares directly registered in their own names cannot trade them on exchange without first transferring them back into the depository system, that is, back into street name. The nominee structure is not a default that investors can easily opt out of. It is the mandatory precondition for market participation.

This enforcement mechanism is rarely examined because it is invisible to most market participants. It operates upstream, at the level of exchange listing rules and clearing system eligibility requirements, before the investor ever enters the picture. The result is that a legal right to direct registered ownership is systematically rendered impractical by market structure rules that serve the operational needs of clearing systems and, not incidentally, the economic interests of the intermediaries those systems sustain.

## First Principles

If one were to design a securities ownership system from first principles, without the legacy of paper certificates, back-office crises, or path-dependent institutional structures, what would it look like?

The core requirements are simple: a buyer should obtain unambiguous legal title to what they have purchased; that title should be recorded reliably and definitively; transfers of title should be fast, final, and verifiable; and the system should be able to handle the volume of a modern exchange without collapsing.

The incumbent system satisfies the last two requirements at the cost of the first. Settlement is fast and final, netting reduces gross settlement obligations dramatically, and the operational machinery is robust. But the buyer does not obtain legal title. They obtain an entitlement, mediated through a chain of intermediaries whose legal obligations to pass through economic rights are contractual rather than proprietary.

The question is whether the operational efficiency and the proprietary ownership can be reconciled, or whether one must be traded for the other. For most of the past fifty years, the answer has been assumed to be yes. That assumption deserves scrutiny.

## Tokenization as Structural Correction

Distributed ledger technology, and specifically the tokenization of real-world assets, is frequently discussed in terms of efficiency gains: faster settlement, reduced reconciliation costs, broader investor access. These are real benefits. But they are secondary to the more fundamental structural point.

When a security is represented as a token on a distributed ledger, and the ledger is the register, the token holder is the registered owner. Legal title and beneficial ownership are not separated across a chain of intermediaries. They reside in the same place, with the same entity. The nominee layer is not reformed or improved. It is made unnecessary.

This is not a novel aspiration. It is a return to how ownership has always worked for directly-held assets such as private company shares, real property, and unlisted bonds, where no CSD intermediates and the investor's name appears on the relevant register as a matter of course. Tokenization extends this model to tradeable assets by solving the problem that the CSD was invented to solve: making transfer fast, final, and scalable, without requiring physical delivery or centralised custody.

Settlement finality, in a tokenized system, is cryptographic rather than institutional. The completion of a transaction on-chain is the transfer of title. There is no downstream clearing system that needs to record a book entry, no nominee that needs to update its participant ledger. The register and the settlement system are the same object.

## The Path Forward

The incumbent CSD structure will not reform itself. The economic interests embedded in it are substantial—securities lending revenue, custody fees, and clearing membership sustain the very entities whose cooperation would be required for change from within.

The more tractable path is parallel construction, and crucially, it does not require waiting for new law or technology. The legal and institutional foundations already exist. The direct registration model already operates within existing frameworks for exchange-listed equities. In the United States, any investor may hold shares through the Direct Registration System, with their name on the issuer's register maintained by the transfer agent, full legal title residing with the investor and no broker intermediating. In Hong Kong, an investor may withdraw shares from CCASS entirely and have the share registrar record them in their own name.

The missing piece is a trading venue that honors this ownership model at the point of transaction. A transfer agent already maintains the legal register, processes direct registrations, handles corporate actions for registered holders, and in most major jurisdictions already holds a participant account at the CSD. An Alternative Trading System—in the United States licensed by the SEC under Regulation ATS, and equivalently a licensed Automated Trading Service in Hong Kong under the Securities and Futures Ordinance—provides a regulated venue for matching buyers and sellers outside the incumbent exchange structure. The two are naturally complementary: when an ATS settles a trade by instructing the transfer agent to update the register directly, settlement and transfer of legal title become the same event. No transit through the CSD nominee pool is required.

Access to incumbent exchange liquidity is preserved through a bridge built into this arrangement rather than bolted on. Because the transfer agent already participates in the CSD system, it can maintain two pools for each issuer: shares held in direct registered form for investors who prefer legal title, and shares held in the CSD pool for investors who wish to access broader exchange liquidity. An investor holding directly can move shares into the exchange-eligible pool when they choose to trade on an incumbent venue, and back into direct registration upon settlement. The transfer agent facilitates this as a routine service, acting as the operational bridge between the direct-ownership world and the incumbent nominee world.

## Conclusion

The nominee structure in modern securities markets is not a design choice. It is an accident of history, a solution to a 1960s operational crisis that became permanent through path dependency, regulatory convention, and the accumulated weight of institutions built around it. It imposes real costs: on investor property rights, on corporate governance, on the transparency of ownership, and on the concentration of systemic risk.

The legal right to hold securities directly has always existed. The technology to make direct ownership compatible with trading-venue speed now also exists. What remains is the institutional and regulatory work of building market infrastructure that reflects what ownership should mean, not what it came to mean as a consequence of constraints that no longer bind.

Tokenization is not a speculative technology bet. Applied to securities ownership, it is the rational conclusion of a first-principles analysis: that investors should hold what they think they hold, that legal title and economic interest should reside with the same party, and that fifty-year-old workarounds should not be mistaken for permanent truths.

## Credit

This article is inspired and influenced by [Ondo Finance - Roadmap to Tokenized Securities](https://www.sec.gov/files/ctf-written-input-ondo-finance-120425.pdf).