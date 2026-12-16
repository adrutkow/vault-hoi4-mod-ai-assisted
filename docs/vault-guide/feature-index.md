# Feature index and playtest checklist

[Field Guide](README.md) · [Shared mechanics](shared-mechanics.md)

The expected results below are based on the mod scripts. Use **Pass** for a result observed in-game, **Fail** for a reproducible mismatch, and **Blocked** when a prerequisite or setup prevented the test. The status column starts open for playtesters. If testing only one half of a diplomatic pair, record which government was human-controlled.

| Feature | Start here | Expected result or useful negative case | Live status |
| --- | --- | --- | --- |
| Country selection | **The Vault, 1936** | All eight Vault tags appear in the scrollable list and load their custom focus trees. | To test |
| Starting rosters and production | Start each country in 1936 | Check the field marshal, general, admiral, chiefs, theorist, three cabinet posts and three high command seats. Check active production lines and available building slots. | To test |
| [National proclamations](proclamations.md) | National Proclamation shortcut | Test both flag choices with the same leader. Confirm the spirit persists through a change in government and the founder bonus stays with its original holder. Check the research option at 24 and 25 factories before 1938 and again on 1 January 1938. | To test |
| [Scientists](proclamations.md#meet-the-scientists) | Start in 1936 and check the matching research facility | Check the scientist’s name and portrait. Complete the research follow-up and verify you can hire them as a political advisor for 100 political power. | To test |
| [Visiting delegations](proclamations.md#visiting-delegations) | Complete a diplomatic follow-up | Try all three replies, a guest with 14 political power, and a war during the reply window. Both full-visit bonuses should expire after 150 days. | To test |
| Couriers and guides | Allus’ Dispatch Office or The Lantern Service | Either job blocks both until the team returns. Wait 120 days in Gogapolis or 150 in Spoodapolia. Check each focus upgrade. | To test |
| Opening programmes and exchanges | [Opening focus table](shared-mechanics.md#opening-programmes-and-exchanges) | Try both domestic choices. Send an exchange offer from each country in separate saves. Verify only one offer if both finish together, and check acceptance, refusal, and a recipient with under 10 political power. | To test |
| Vault Exhibition Circuit | [Exhibition table](shared-mechanics.md#vault-exhibition-circuit) | Open an exhibit and try each visitor commission in separate saves. Check both countries’ rewards and the host’s report. The chosen commission closes the alternative, and an embargo blocks a visit. | To test |
| Speedland opening | **The First Shift Budget** and **Automation I** | Try dockside crews and the foundry payroll in separate saves. Each grants its listed reward once. The next weekly tick adds base Pollution. | To test |
| Minions and robots | **Open the Second Shift Lab** | The minion route unlocks repeatable manpower. The robot route unlocks sentry improvements. Check the branch lockout. | To test |
| Speedland’s faith | **Reject Unholy Technology** | Faith rises after the religious choice. Eligible decisions deduct Faith and deliver the listed reward. | To test |
| Warsaw and Berlin | **The Baltic Crossroads** | Try each side in a separate save. Verify the ally’s answer, faction or guarantee outcome, and terms for a merger. | To test |
| Antoshkin | **The Antonian Arrivals** | Accept, wait through the advisor gate, hire him, then verify the service requirement and the armor upgrade. Test refusal in a separate save. | To test |
| Pollution crisis | **The Pollution Cloud** | Check 35, 70, and 100 with both countries eligible. Separately test cleanup and a Speedland-initiated offensive. | To test |
| Biters’ combat and politics | **Brood Evolution**, **A Signal Between Nests** | Test one evolution decision, one alternate leader, and **KFC Biter’s Revolution** with an eligible Antonland. | To test |
| Antonian provincial charter | **Offer Provincial Charters** | Check 35 Reach and 45 political power. Compare immediate AI transfer, human acceptance, and refusal. Integrate the district and look for the next charter. | To test |
| Upper Volga purchase | **The Upper Volga Compact** | An eligible Soviet purchase transfers the district and costs 60 political power. An ineligible district cannot be bought. | To test |
| Antonian rail corridor | **Claim the Western Railway** | Verify claims, a war goal against the current owner, occupied-state settlement through armistice, and postwar integration. | To test |
| Antonian Touring Office | **A New Era** | Try a premiere or a matinee. Track Cultural Reach before and after the click and check provincial fallback conditions if Moscow is lost. | To test |
| Homiki and northern expansion | **Register the Boxside Reserves**, **The Homik Guard and the Frontier** | Try the recruitable reserves, a Tver offer or claim, and integration after acquisition. | To test |
| Obelisk | **The Obelisk by the Works** | Check the worldwide notification and one final payout. Balanced offers four domestic wishes. Start an Unbound game to test the atlas and a territorial target that no longer exists. | To test |
| Gogapolis founding | **A City Appears** | Check both mutually exclusive routes. Overnight ownership and cores are separate steps. The slower route opens contiguous expansion. | To test |
| Riga trade | **Silk Road Trading Ledger** | Buy a cargo and verify its resource amount, duration, and reserve cost. | To test |
| Riga expansion and France | **Draft the Baltic Maritime Charter**, **The French Manifest** | Compare a peaceful charter route with a claim, then try the boycott and a request for coalition participation. | To test |
| Kuwait Accord | **The Kuwait Protectorate** | Verify the relevant country receives the offer, reserves are charged on success, and the tanker decision moves oil only while the terms hold. | To test |
| Riga’s pony delegation | **An Equestrian Delegation** | Verify the unlocked ponies appear where expected and their portraits and effects load. | To test |
| Lean reconstruction and defense | **Time to Rebuild**, **Rebuild the Arsenals** | Check building and supply rewards and confirm the guard focuses support an early land army. | To test |
| Democratic Lean Kingdom | **Seat the Elected Parliament** | Follow the debt and recovery focuses through **Greatest of All Time** and check political and economic effects. | To test |
| Greek union and Vault Pact | **Call the Panhellenic Congress**, **Found the Vault Pact** | Check Greek acceptance and refusal, the displayed name after union, and individual invitations to the other Vault countries. | To test |
| Spoodapolia settlement | **Winner of the Vault War** | Check a border-demand tier and use **The Northern Settlement** on eligible land you hold. | To test |
| Winter logistics and railway | **Light the Winter Channel**, **A Cold-Start Trial with Speedland** | Check the train and technical terms with both signatories and confirm the reply reaches the sender. | To test |
| Rice and Lean machinery | **Speedland and the Lean Kingdom** | In separate saves, try sharing, buyout, and war. Sign a machinery deal and observe what happens if Lean Kingdom loses Attica (47). | To test |
| Bilateral charters | [Postal and freight agreements](shared-mechanics.md#postal-and-freight-agreements) | Send from both sides when possible. Check recipient choices, payment if applicable, and both countries’ rewards. | To test |
| Eleven joint projects | [Sponsor focus table](shared-mechanics.md#joint-vault-projects) | Finish one sponsor focus. Test full terms, limited terms, and refusal. Check both countries’ balances and the retry timer. | To test |
| Works Board | **Vault Works Board** | Three countries pledge different jobs. Commission a round and check one joint stores draw per active pledge. | To test |
| Relief | **Vault Relief Service** | Test requests and unsolicited offers, civilian and field relief, and the partial refund on a refused request. | To test |

If CWTools flags a feature, include the diagnostic code and the game behavior you saw. For timed cargo, compare the state’s resource production before the decision, after the click, and after expiry. For a popup with a blank country or state name, capture the popup even if the transfer or reward succeeded.
