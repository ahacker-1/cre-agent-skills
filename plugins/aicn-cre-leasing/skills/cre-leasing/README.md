# CRE Leasing Claude Code Plugin

Part of the `aicn-cre-leasing` Claude plugin. Install the plugin, or copy this folder into your Claude Code skills directory to use `/cre-leasing`. The repository README covers both.

The plugin includes:

- 5 leasing skills
- 2 leasing knowledge bases
- 5 shared lease-structure and TI references copied from the office, industrial and retail packs, so cross-links resolve
- 1 offline calculator, `tools/leasing/lease_economics.py`, with tests and two example files

Use it for U.S. office, industrial and retail lease LOIs, proposal comparison, net effective rent and occupancy cost, tenant space requirements, and leasing pipeline and renewal negotiation briefs.

To run the tests: `cd tools/leasing && python3 -m unittest test_lease_economics`
