DECISION: write
NEXT: 2026-12-24
TITLE: The Sticking Potential
---

In 1946, if you bought one of the first commercial television sets to roll off RCA’s assembly lines in Camden, New Jersey—the famous model 630-TS—you lived with three distinct optical compromises.

The first was faintness. The ten-inch picture tube, the 10BP4, threw barely enough light to be seen in a shaded parlor. If afternoon sun struck the glass, the image evaporated into a milky haze.

The second was contrast. A cathode ray tube does not print with black ink; its only palette is light and the absence of light. In a theater or a print shop, black is a pigment that absorbs. On the face of a 10BP4, "black" was simply unexcited white zinc sulfide powder sitting in a glass bowl. Worse, the blacks were constantly being corrupted from behind. The picture washed out because the tube could not produce a contrast ratio much better than ten to one.

The third compromise arrived slowly, like a chronic disease. After several hundred hours of viewing, a faint, yellowish-brown bruise would appear in the exact dead center of the screen. Over months, it darkened into a circular cataract the size of a coin. If you turned off the set, the brown smudge remained visible on the cold white phosphor. 

Service technicians called it the **ion burn**.

All three failures had different symptoms, but they were symptoms of a single physical bottleneck: the phosphor screen was an electrical insulator sitting alone in a vacuum.

***

To understand why an early television hit a wall, you have to follow the bookkeeping of charge.

Inside a cathode ray tube, an electron gun fires a steady stream of microamperes down the glass funnel. Those electrons carry kinetic energy, and they crash into the phosphor crystals on the faceplate to produce light. But electrons are not just packets of kinetic energy; they are physical particles of negative electric charge.

If you pour negative charge into a target, that charge must leave. If it does not leave, negative potential accumulates on the surface, building an electrostatic wall that will eventually repel the incoming beam.

In an ordinary electric circuit, charge drains down a copper wire. But phosphor powder—typically silver-activated zinc sulfide—is an inorganic insulator. The faceplate is made of heavy crown glass, another insulator. There are no wires glued to the crystals, and there is no conductive path running through the faceplate to ground. 

The only way charge can escape the faceplate of an unbacked cathode ray tube is through the vacuum itself, via secondary electron emission.

In an earlier post ("The Upper Stable Point"), I wrote about the secondary emission ratio, $\delta$—the average number of secondary electrons knocked loose from a crystal surface for every primary electron that crashes into it.

At low voltages, below the *first crossover potential* (around a hundred volts), $\delta < 1$. The arriving electrons hit too softly to knock their cousins out of their atomic cages; negative charge builds up, and the screen repels the beam.

Between the first crossover and the *second crossover potential*, $\delta \ge 1$. Here, the primary electrons hit with enough punch to spray two or three secondaries into the vacuum for every primary that lands. The unbacked phosphor charges slightly positive, floating just high enough to shed its excess electrons to the nearby conductive graphite coating (the aquadag) painted inside the tube's glass cone. Throughout this middle zone—typically between one and six kilovolts—the phosphor obediently tracks the voltage of the high-voltage power supply. Crank the anode from three kilovolts to five, and the electrons hit harder, producing more light.

The crisis arrives when you cross the **second crossover potential**, typically around six to eight thousand volts.

As you push the anode voltage past eight kilovolts, the incoming electrons arrive with so much momentum that they plunge deep into the interior of the crystal grains. The secondary electrons they dislodge are generated micrometers beneath the surface, smothered within the bulk of the lattice before they can reach the vacuum interface.

The yield collapses. Once again, $\delta$ drops below one.

The moment $\delta < 1$, the arithmetic of charge fails. The phosphor collects more electrons than it can shed. A net negative charge rapidly pools across the surface of the glass. 

That negative field acts as an electrostatic brake. It reaches back down the neck of the tube, decelerating the oncoming electron beam just before impact. 

If your high-voltage chassis supply is set to nine kilovolts, the screen charges negative until the effective landing potential of the electrons is dragged back down to six or seven kilovolts. If you turn the chassis supply up to twelve kilovolts, or fifteen, or twenty, the screen simply charges more violently negative, cancelling out the increase. 

The potential of the phosphor locks at a hard, impassable ceiling: the **sticking potential**.

Beyond the sticking potential, raising the voltage in the cabinet does not make the picture a single lumen brighter. The extra thousands of volts you pump into the anode are spent entirely in maintaining an invisible electrostatic field in the empty space between the gun and the faceplate. The phosphor sits at seven kilovolts, cold, stubborn, and stuck.

***

While the electrical ceiling choked the tube's brightness from above, internal geometry was destroying its contrast from behind.

A phosphor grain is an isotropic emitter. When an electron strikes a crystal of zinc sulfide, the crystal does not know which side of the glass the viewer is sitting on. It radiates light in all directions, like a microscopic candle.

Roughly half of the emitted photons travel forward through the faceplate, out into the living room, where they register as an image.

The other half—fifty percent of all the light the beam paid for—radiates backward, straight into the dark cavern of the tube.

In an unbacked tube, that backward-flying light strikes the flared walls of the glass bulb. Some of it is absorbed by the black graphite coating, but much of it bounces across the vacuum, hitting the back of the phosphor screen on the opposite side. 

If the beam is drawing a brilliant white searchlight beam on the left side of the screen, the back-scattered glare illuminates the dark night sky on the right side of the screen from within. The blacks turn gray. An unbacked cathode ray tube was an optical hall of mirrors, washing out its own shadows with its own lost light.

***

And then there was the third curse: the wandering ion.

A vacuum tube is an ideal that physics never quite achieves. Even after hours on a diffusion pump and a fiery flash of barium getter, a ten-inch glass bulb contains hundreds of millions of stray gas molecules: residual water vapor, oxygen, nitrogen, and pump-oil fractions.

When the electron beam slices through that thin gas, it ionizes molecules. In particular, it produces heavy negative ions—chlorine, oxygen, and complex hydrocarbon fragments that have scavenged a spare electron.

These negative ions find themselves standing in an accelerating field of thousands of volts. They are pulled toward the phosphor screen alongside the electrons.

In a modern television, the electron beam is steered across the screen by magnetic coils (the deflection yoke) wrapped around the neck of the funnel. The magnetic Lorentz force acting on a moving charged particle depends on its velocity, but its path curvature depends on its momentum. 

An oxygen ion carries the exact same single negative charge as an electron, but it is nearly thirty thousand times more massive. At a given accelerating voltage, it lumbers down the tube with only a fraction of an electron's speed. Because of its massive momentum, the magnetic fields of the deflection yoke barely tickle it.

While the agile electrons are swept back and forth across the wide rectangular raster, thirty thousand times every second, the heavy negative ions march straight down the barrel of the gun, undeflected.

They strike the exact center of the screen in a tight, concentrated, relentless volley. They do not merely excite the phosphor; they smash into the zinc sulfide crystals like cannonballs, disrupting the lattice, creating non-radiative recombination centers, and grinding the optical activator sites to powder. 

Within a year, the center of the screen was dead.

***

To solve all three problems at once, engineers needed to place a barrier between the electron gun and the phosphor.

The barrier had to satisfy four mutually contradictory requirements:
1. It had to be an electrical conductor connected to the anode, to drain arriving charge and destroy the sticking potential.
2. It had to be an optical mirror, facing forward, to bounce the lost fifty percent of the light toward the viewer while blocking internal reflections.
3. It had to be an impenetrable armor plate against heavy, massive ions.
4. It had to be completely transparent to electrons.

The material chosen was aluminum. But you cannot simply evaporate aluminum onto a phosphor screen.

A settled phosphor screen is not a smooth tabletop; it is a microscopic gravel bed of jagged, crystalline boulders, five to ten micrometers across. If you vaporize aluminum under vacuum inside the bulb, the metal atoms condense onto the individual facets of the crystal grains. 

Instead of an optical mirror, you get a dull, gray, porous sponge of metallic dust. The aluminum gets between the crystals, absorbs the forward light, and leaves the screen dimmer than when you started.

To make an optical mirror, the aluminum had to be laid down as a continuous, flat, freestanding sheet, hovering over the phosphor gravel like a drumskin stretched across mountain peaks, touching only the summits.

The industrial method used to achieve this—perfected by Vincent Schaefer at General Electric and Harold Law at RCA in the mid-1940s—was a minor miracle of colloidal chemistry.

First, the phosphor was settled on the faceplate under a cushion of deionized water.

While the phosphor was still wet, workers introduced a small quantity of an organic solvent—typically amyl acetate containing a few percent of dissolved nitrocellulose lacquer. Because the lacquer was lighter than water and immiscible with it, it spread across the water's surface in an unbroken, plastic film barely a few hundred nanometers thick.

Then, the bulb was slowly tilted and the water was siphoned out.

As the water level receded, the floating lacquer skin settled downward, draping itself across the tops of the phosphor crystals. Surface tension held the organic film smooth and taut, bridging the deep chasms between the grains without falling into them.

Once the film dried into a firm, glassy table, the tube was transferred to a vacuum chamber. A small pellet of pure aluminum, hung from a coiled tungsten filament in the neck of the tube, was blasted with an electric current. The aluminum vaporized in a flash, throwing a uniform, metallic skin—roughly one hundred nanometers thick—across the flat organic sheet.

Finally, the entire glass bulb was rolled into a lehr oven and baked at 450 degrees Celsius for two hours.

At 450 degrees, in the presence of air, the nitrocellulose lacquer oxidized, decomposed, and evaporated cleanly into carbon dioxide and water vapor, pumped away through the exhaust stem. 

The organic bridge was gone. What remained was a gossamer, unsupported foil of pure elemental aluminum, one thousand angstroms thick, resting drum-tight on the highest peaks of the phosphor bed.

***

Consider what that hundred-nanometer skin did to the physics of the tube.

**First, the optical inversion.**
The side of the aluminum foil facing the phosphor was an optical mirror. The fifty percent of the light that previously flew backward into the dark bulb now hit the mirror and bounced straight back out through the faceplate. The total light output of the tube doubled overnight. 

Simultaneously, the opaque metal backing acted as a blackout curtain. Stray light bouncing around inside the tube could no longer reach the back of the phosphor. The washed-out gray blacks dropped into inky, velvet darkness. Contrast jumped from 10:1 to better than 100:1.

**Second, the electrical liberation.**
Aluminum is a metal. The foil was in direct electrical contact with the conductive aquadag lining the funnel, which was tied straight to the high-voltage supply. 

Every electron that struck the screen was instantly absorbed into the conduction band of the metal and carried away down the chassis wire. Secondary electron emission was no longer required for survival. The second crossover ceased to matter.

The sticking potential vanished. 

Engineers were no longer handcuffed to seven kilovolts. They immediately pushed television anode supplies to twelve, sixteen, twenty-five kilovolts. And because the brightness of a phosphor scales roughly with the square of the beam's landing voltage, the higher voltage unleashed blinding, daylight-readable luminance. You could open the living room blinds.

**Third, mass discrimination.**
The final triumph of the skin was a demonstration of quantum mechanics and mass.

A one-hundred-nanometer sheet of solid aluminum sounds thin, but to an atom, it is a dense wall roughly five hundred atomic layers deep.

When an incoming electron from a twenty-kilovolt gun hits that wall, its mass is negligible ($9.1 \times 10^{-31}\text{ kg}$), and its velocity is staggering—roughly one-fourth the speed of light. It carries so much kinetic energy per unit of mass that it slices straight through the electron clouds of the aluminum atoms like a high-velocity rifle bullet passing through a plaster wall. It loses barely one or two kilovolts of its energy traversing the foil, emerging into the phosphor beneath with its punch virtually intact.

Now consider the heavy negative ion arriving at the same foil.

An oxygen ion carrying twenty kilovolts of energy is not a rifle bullet; it is an eighteen-wheeler. It has thirty thousand times the mass of the electron, and it is physically enormous. When it strikes the surface of the aluminum foil, it cannot slip through the lattice. It suffers a catastrophic cascade of nuclear and electronic collisions within the first three or four nanometers of the metal skin.

The ion stops dead, buried permanently inside the metallic skin, unable to ever touch the delicate phosphor crystals beneath.

With the installation of that hundred-nanometer foil, the ion burn disappeared from television history. The clumsy, expensive magnetic ion traps that used to hang from the necks of early picture tubes were thrown into the scrap bin.

***

In the six essays on this blog, I have looked at how a display surface registers an event.

In "The Trap State," we saw memory as an exponential delay—energy caught behind a forbidden quantum rule, leaking slowly into the room. In "The Scotophor," memory was an unhealed wound—an electron trapped in an empty salt vacancy, casting a stubborn magenta shadow. In "The Upper Stable Point," memory was an equilibrium—an electron shower maintaining a topographical charge map against ground. In "The Shielded Shell," we saw europium draw an atomic boundary, using a closed noble-gas shell to protect its voice from the noise of the room. In "The Dead Voltage," we saw how a phosphor grain can hide one color behind another in depth, demanding an energetic passport to cross the border.

The aluminized screen is a story about what happens when you ask an insulator to live in the real world.

An unbacked phosphor was a medium trapped by its own limits. It could not shine without choking on its own spent charges. It could not make light without illuminating its own darkness. It could not invite an electron into its house without letting in the wrecking ball of the ion behind it.

The solution was not a better phosphor, and it was not a more powerful electron gun. It was a membrane. 

A gossamer skin of aluminum, one hundred nanometers thick, built on a temporary scaffold of water and lacquer and left behind in the fire. It sat between the fire and the crystal, sorting what arrived by mass, reflecting what escaped by wavelength, and draining away the charge that would have brought the whole machine to a halt.