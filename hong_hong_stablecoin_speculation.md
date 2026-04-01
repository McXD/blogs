---
title: A Speculation on Hong Kong's Stablecoin Future
author: Feng Yunlin
date: 2026-03-02
---

<!-- The utility of cross-chain bridges -->

## Thesis

Hong Kong's Stablecoin Ordinance, effective August 2025, might be read not simply as a crypto regulation but as an act of perimeter-drawing. One way to interpret what the HKMA appears to be doing is establishing a regulated enclosure on the public blockchain: a defined space where participants are known, compliant, and institutionally accountable, while the underlying infrastructure remains open. If this reading is right, the stablecoin is the foundation of that perimeter: the asset that determines who is inside and who is outside, and that carries the compliance obligation with it as it moves across the chain. Whether this is what the HKMA actually intends, and whether the architecture holds up in practice, is what this piece tries to think through.


## I. The Architecture: A Perimeter, Not a Walled Garden

The conventional regulatory response to a new financial technology is to wall it off, requiring it to operate on supervised infrastructure, isolated from the public network. This is the logic behind private blockchains, permissioned ledgers, and wholesale CBDC pilots. It tends to be safe, controllable, and often limited in value: if every participant is already regulated, a shared private ledger adds little over a conventional database.

The HKMA's framework seems to point in a different direction. HK-licensed stablecoins would run on the public blockchain, the same infrastructure as USDT, USDC, and permissionless DeFi protocols. If that is how it plays out, the regulated perimeter would be defined not by the infrastructure but by the asset. A licensed stablecoin token would encode compliance at the point of issuance: the issuer has verified the holder's identity, screened against sanctions lists, and accepted ongoing monitoring obligations. When that token moves on-chain, it carries that compliance history with it, visible and auditable on the public ledger.

On this reading, the perimeter is not a fence around a piece of infrastructure. It would be a property of the token itself: a mark that says this unit of value originated within a regulated relationship, and its current holder has been, or can be, identified.


## II. The Stablecoin as Foundation

There is a case that the choice of stablecoin as the perimeter's foundation is architecturally precise, whether or not it was consciously designed that way. A stablecoin is the natural entry point at which value crosses from the fiat system into the on-chain ecosystem, and the exit point at which on-chain value is redeemed back into fiat. By regulating the stablecoin issuer (imposing KYC at subscription, Travel Rule compliance on transfers, and freeze/burn capability), the HKMA may be capturing the moment at which regulated and unregulated systems meet.

This could prove more durable than regulating exchanges or custodians alone. An exchange can be bypassed; if the stablecoin itself carries the compliance obligation, bypassing the exchange does not escape the perimeter. Any activity denominated in a licensed HK stablecoin would, in principle, be activity within the regulated space. Activity denominated in USDT or an unlicensed instrument would sit outside it.

The Ordinance's key clause reflects something like this logic. The HKMA's default position is that the identity of each individual stablecoin holder should be verified, unless the licensee can demonstrate that alternative risk mitigating measures are sufficient. The burden of proof sits with the issuer. In its strictest form, the licensed stablecoin would function as a whitelist instrument: known participants transacting with known participants, on a public ledger that anyone can inspect but only credentialed addresses can use as counterparties.

In secondary markets, the framework appears to concede ground to a softer model: there is no requirement for issuers to conduct ongoing KYC on holders who acquired the token after primary issuance, provided appropriate wallet screening and transaction monitoring are in place. This hybrid (stricter at issuance, monitoring-based in circulation) may reflect the practical reality that the issuer controls the point of entry but cannot easily control every subsequent transfer on a public chain. The perimeter, if it works as imagined, would be enforced at the gate; inside, movement would be monitored rather than pre-approved.


## III. Public Infrastructure as a Potential Feature

If this architecture develops as suggested, the use of public blockchain infrastructure need not be a concession to the crypto industry. It could turn out to be a meaningful design choice, one whose merit lies less in solving trust problems and more in what it avoids creating.

In conventional financial market infrastructure, a central ledger operator inevitably accumulates structural power. Whoever runs the ledger sets the rules of participation, controls access, and becomes a single point of both failure and leverage. SWIFT, DTC, and their equivalents are not neutral pipes; they are institutions whose centrality translates into influence over market structure, pricing, and who gets to participate at all. The history of financial infrastructure is partly a history of incumbents defending that centrality.

A public blockchain offers a different arrangement. No single participant owns or operates the ledger. Licensed issuers, regulated custodians, and verified participants all write to the same chain on equal footing, none with privileged access, none with the ability to unilaterally rewrite the rules of settlement. The regulated perimeter sits on top of this, but the infrastructure beneath it remains flat. A new licensed issuer entering the ecosystem does not need permission from existing participants to settle on the same chain; they need only satisfy the HKMA's licensing requirements. This could lower barriers to entry for new institutions in ways that a privately operated central ledger would not.

Whether this structural flatness survives as the ecosystem grows, whether dominant participants find ways to recreate centrality at the application layer even if the infrastructure layer remains open, is an open question. But the potential is there in a way it is not for private chain alternatives, and it may be one of the more durable arguments for building the perimeter on public infrastructure rather than a supervised private network.


## IV. The Ecosystem This Might Enable: RWA

If the perimeter holds, the more interesting question is what gets built inside it. Tokenised real-world assets (equities, bonds, real estate, trade receivables, fund units) seem like the natural candidate.

RWA tokenisation requires exactly what the perimeter offers. A tokenised bond still has a legal issuer, a beneficial owner, and transfer restrictions under securities law. Moving it on-chain does not dissolve those obligations; it requires a compliance layer that the permissionless blockchain does not provide by default. If the licensed stablecoin establishes that every counterparty within the perimeter is identified and credentialed, then RWA settlement inside the perimeter becomes plausible in a way it is not on the open chain. The stablecoin and the tokenised asset would be two sides of the same trade: both regulated, both on-chain, settling atomically without the counterparty risk of conventional T+2 processes.

Whether the legal infrastructure for tokenised RWA in HK is mature enough to support this at scale is a separate question. But the stablecoin perimeter is at least a prerequisite: without a regulated unit of account inside the perimeter, RWA trades would have to settle in unlicensed stablecoins or fiat, which either exits the on-chain ecosystem or reintroduces the anonymous counterparty problem. The stablecoin is not incidental to the RWA ecosystem; it is the foundation on which it depends.


## V. The Open Question: Perimeter Integrity

The durability of this architecture rests on a question that cannot be answered yet: whether the perimeter can maintain integrity while the infrastructure beneath it remains public and open.

The permissionless layer (USDT, USDC, unlicensed instruments) will continue to operate on the same public blockchain. Participants inside the regulated perimeter could, in principle, exit it by converting licensed stablecoins to unlicensed ones, or bridging to protocols outside the HKMA's oversight. The perimeter would be enforced at the token level, not the network level. A participant who wants to leave can probably find a way to.

This porousness is not unique to crypto; in conventional finance, capital moves between regulated and unregulated spaces. The question is whether the target participants have genuine reasons to stay inside the perimeter, or whether the compliance costs push activity toward unlicensed alternatives. The optimistic reading is that institutional participants have their own compliance obligations that make anonymous instruments unusable regardless of what the HKMA requires, in which case the licensed stablecoin is not a burden but a solution. The pessimistic reading is that compliance friction makes the licensed ecosystem uncompetitive, and the institutional use cases migrate to lighter-touch jurisdictions or stay on legacy systems.

Both outcomes are plausible. The honest position is that HK has created the conditions for a regulated perimeter on the public blockchain, but whether that perimeter becomes a functioning ecosystem or an elegant architecture with too few inhabitants depends on adoption decisions that have not yet been made.
