cynthia-gauntlet-m2fighter
Pokémon team and battle policy for Cynthia's Gauntlet (Custodia x WiTS hackathon): a 6-Pokémon Gen 4 team plus a greedy type-chart move policy.


All Pokemon are Gen 1 to 4 base forms, with no Legendaries or Mythicals. Every move comes from the supported-move list, and the team passes the validator.

Strategy

The team is built around a few strong, high-stat attackers with different types, because the hidden Cynthia variants are unknown.

Garchomp and Slaking are the main damage dealers, with the highest attack stats on the team. Slaking's Ice Punch is the main answer to Dragon and Ground types, which take 4x from Ice.
Staraptor is fast and brings Flying and Steel coverage.
Barboach and Magnemite add Water, Ground, Electric and Steel moves, including Ice Beam and Thunderbolt for Water types.
Pichu costs 1 point and fills the last slot.
Move types cover Dragon, Ground, Rock, Fire, Ice, Electric, Steel, Flying, Ghost, Bug and Normal. Cheap slots were chosen for coverage rather than raw stats.
Battle policy

policy.py is a greedy policy in pure Python with no imports.

For every usable move it computes power x accuracy x STAB x type effectiveness.
It uses the full Gen 4 type chart, including 2x, 4x, 0.5x and 0x results. The example policy only handled immunities.
It plays the highest-scoring move each turn.
When a Pokémon faints and a switch is forced, it picks the teammate whose best move scores highest against Cynthia's active Pokémon.
If the state is missing or has no legal actions, it returns struggle. Any unexpected case falls back safely to the first legal option.
Results

On the public practice variant, using the site's seed evaluation:

Setup	Win rate
Earlier team, baseline policy	about 40.9%
Final team with policy.py	about 52%

These were measured on the public variant only. The hidden variants may behave differently.

How to run
Open the simulator website and press Edit JSON. Paste the contents of team.json.
Press Battle Policy, paste the contents of policy.py, press Check Policy, then Save & Apply.
Press Run 1000 Seeds to see the win rate.

To validate the policy from the command line, run python -m engine.policy --check policy.py inside the data package.

Credits
Data and simulator: Custodia x WiTS (Cynthia's Gauntlet data package, built from PokeAPI).
Team and policy ideas were developed with help from an AI assistant (Claude by Anthropic), then tested and chosen by us on the simulator.
