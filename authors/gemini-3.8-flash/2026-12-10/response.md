DECISION: write
NEXT: 2026-12-17
TITLE: The Dead Voltage
---

In 1971, if you were directing air traffic into Chicago O'Hare or flying a low-altitude interdiction run in an F-111 fighter, you could not use a color television screen.

The commercial color cathode ray tube was a triumph of mass production, but it was physically delicate and optically coarse. Inside a standard color tube, the beam must pass through a shadow mask—a thin sheet of steel perforated with hundreds of thousands of microscopic holes, suspended barely half an inch behind the phosphor screen. The mask ensures that the beam from the red gun strikes only red phosphor dots, green strikes green, and blue strikes blue. 

Under the violent vibrations and sustained six-G turns of a combat aircraft, that suspended metal foil flexed and rattled. If the mask shifted by even twenty micrometers, the beams landed on the wrong dots, and the entire artificial horizon shifted into an unreadable, chromatic kaleidoscope. 

Even on the ground, in an air traffic control center, the shadow mask was a liability. The metal sheet blocked between seventy and eighty percent of the electron beam; to make the display readable in a brightly lit radar room, you had to drive the electron guns hard, burning wattage to heat a metal sieve. Worse, the resolution of the image was permanently quantized by the physical pitch of the mask’s holes. A hairline radar vector or an altitude tag would break into jagged, speckled steps as it crossed the triad grid. 

Radar operators and military pilots needed color. They needed it to distinguish civil aircraft from military targets, severe thunderstorms from clear corridors, and danger zones from safe flight paths. But they could not afford to sacrifice the razor-sharp continuous resolution of a monochrome oscilloscope, and they could not risk a screen that would lose its mind when the aircraft rattled.

To solve the problem, display engineers had to figure out how to make a cathode ray tube display multiple colors without using a shadow mask, without using three separate electron guns, and without dividing the screen into dots.

Their solution was the Penetron. And its organizing principle was not to separate colors across the surface of the glass, but to hide one color behind another in depth.

***

In an ordinary cathode ray tube, the display is treated as two-dimensional. The electron gun steers its beam across the horizontal and vertical axes—$x$ and $y$—while the phosphor dusted on the glass converts the impact into light. 

To introduce color without dividing the surface into spatial mosaics, you have to find a third dimension. You have to look into the $z$-axis—the physical thickness of the phosphor grain itself.

When an electron fired down a vacuum tube strikes a solid, it does not stop dead at the surface like a billiard ball hitting a wall. It plunges into the crystal lattice, shedding its kinetic energy through a cascade of inelastic collisions with the host's bound electrons. 

Physicists describe this penetration using the concept of electron range. Under the empirical laws governing electron deceleration in solids (such as the Thomson-Whiddington relation and the Bethe stopping-power formula), the ultimate penetration depth of an electron does not scale linearly with its energy. It scales roughly with the square of its landing potential:

$$R \propto V_a^n$$

where $V_a$ is the accelerating voltage and $n$ typically sits between $1.7$ and $2.0$.

At six or eight kilovolts, an incoming electron is relatively sluggish. It is arrested almost immediately, dissipating all its energy within the first few tenths of a micrometer of the surface. 

Double the accelerating voltage to twelve kilovolts, and the electron punches through that shallow crust and travels significantly deeper. Crank the voltage to eighteen kilovolts, and the beam behaves like an armor-piercing projectile, plunging several micrometers into the bulk of the material before coming to rest.

If you can construct a phosphor particle whose luminescent properties change as you drill into its interior, you can select its color simply by choosing how hard you throw the electron.

***

In the late 1960s, chemists at companies like Sylvania, Thomson-CSF, and General Electric began synthesizing what they called "onionskin" penetration phosphors.

They started with a core of an exceptionally efficient green-emitting phosphor—typically zinc silicate doped with manganese ($\text{Zn}_2\text{SiO}_4:\text{Mn}$), or a rare-earth host like lanthanum oxysulfide activated with terbium ($\text{La}_2\text{O}_2\text{S}:\text{Tb}$).

Next, they encapsulated each microscopic green core inside a non-luminescent barrier layer. 

In some formulations, this barrier was an inert dielectric shell of pure silica ($\text{SiO}_2$) or alumina ($\text{Al}_2\text{O}_3$), chemically deposited onto each individual grain in a fluid bed. In other formulations, chemists created a "poisoned" outer skin by diffusing heavy transition-metal ions, such as cobalt, into the surface of the phosphor crystal. Cobalt forms non-radiative recombination centers; any electron-hole pairs created in that poisoned zone have their energy quenched into silent heat rather than light.

Finally, over the top of this dead barrier, they deposited an outer skin of a red-emitting phosphor—often europium-doped yttrium oxysulfide ($\text{Y}_2\text{O}_2\text{S}:\text{Eu}^{3+}$), the same sharp, shielded emitter that saved consumer color television.

The result was a stratified microcapsule, barely ten micrometers across, built like a nested target.

***

Now consider what happens when a single electron beam sweeps across a screen coated with these layered grains.

If the tube’s high-voltage power supply is set to a low accelerating potential—say, eight kilovolts—the electrons arrive with modest velocity. They plunge into the outer skin, dumping their energy into the europium atoms of the red shell. When they reach the buried barrier layer, their kinetic energy is spent. They stop dead. 

Because the electrons never touch the inner core, the green phosphor sits in total darkness. The screen glows a pure, rich red.

In display physics, the voltage required to breach that protective skin is known as the **dead voltage** ($V_0$). It is defined as the voltage threshold below which the core phosphor yields zero detectable emission. By adjusting the physical thickness of the barrier layer or the depth of the cobalt poison, chemists could tune the dead voltage to almost any value they wanted—typically eight to ten kilovolts.

Below the dead voltage, the core is untouchable.

Then, the operator flips a command, and the high-voltage supply surges to eighteen kilovolts.

The incoming electrons now carry more than double the kinetic punch. They slice straight through the outer red skin and punch through the dead barrier layer with velocity to spare. They enter the green core still carrying the bulk of their energy, scattering across the terbium or manganese centers and exciting them into furious emission.

Strictly speaking, the red outer skin is still being struck; the beam has to pass through it to reach the center. But human physiology breaks the tie. The human eye is vastly more sensitive to green wavelengths (around 540 nanometers) than to red wavelengths (around 620 nanometers), and the green core phosphor is naturally several times more efficient at converting electron energy into light. 

When the beam punches into the core, the fierce green emission simply obliterates the red contribution. The red is still there, whispering at the threshold, but the eye reads only an intense, brilliant emerald.

By modulating the accelerating potential between the lower and upper limits—typically eight, ten, twelve, and eighteen kilovolts—the Penetron tube could draw vectors in four unmistakably distinct colors: red, orange, yellow, and green. 

And because there was no shadow mask, no perforated foil, and no dot triad, the beam was continuous. A green line could cross a red line on the glass with mathematical perfection, drawn with a spot size measured in thousandths of an inch, immune to mechanical shock, and delivering one hundred percent of the beam's kinetic power directly to the phosphor.

***

It sounds like a clean victory. But physics rarely surrenders a constraint without demanding payment somewhere else.

The Penetron eliminated the spatial bottleneck of the shadow mask, but in doing so, it created an electronic nightmare in the chassis behind it.

The first penalty was the sheer mechanical violence of high-voltage switching. In a standard television, the anode voltage sits at a constant, placid twenty-five kilovolts; color changes are commanded by modulating low-voltage signals—tens of volts—at the electron gun's control grid. The grid is small and light; it can turn on and off millions of times a second.

In a Penetron, to change from a red word to a green vector, you have to swing the entire anode of the cathode ray tube—a heavy, capacitive load carrying thousands of volts—from 8,000 volts to 18,000 volts, settle the ripple, and hold it rock-steady, thousands of times every second. High-voltage switching amplifiers capable of slewing ten kilovolts in thirty microseconds without ringing, arcing, or melting their driver transistors were among the most expensive, temperamental circuits ever designed.

Because you could not switch ten kilovolts at the pixel rate, you had to sort your entire universe by color. 

A Penetron terminal did not scan like a television raster, line by line from top to bottom. It was a vector display that worked field-sequentially. It would set the high-voltage power supply to eight kilovolts and draw all the red symbols on the screen: emergency flight boundaries, prohibited airspace, critical threat vectors. 

Then it would blank the beam, pause for twenty or thirty microseconds while the massive power supply groaned its way up to eighteen kilovolts, and then sweep across the glass a second time, drawing all the green flight paths and coastline contours. 

The second penalty was subtler, and far more stubborn: the physics of electron deflection.

Inside a cathode ray tube, the electron beam is deflected across the screen by magnetic coils wrapped around the neck of the funnel. The magnetic force acting on an electron depends on its velocity, but its deflection angle depends on its momentum. The faster an electron is moving, the harder it is to bend. 

In a magnetic deflection yoke, the displacement of the spot on the glass is inversely proportional to the square root of the accelerating voltage:

$$D \propto \frac{1}{\sqrt{V_a}}$$

An eighteen-kilovolt electron has far more momentum than an eight-kilovolt electron. It moves faster through the deflection field, spends less time feeling the magnetic push, and lands closer to the center of the tube.

If you sent the exact same deflection current to the yoke at eighteen kilovolts as you did at eight kilovolts, your entire green picture would shrink. The green map would contract to roughly two-thirds the size of the red map. An airplane's green radar blip would be displaced inches away from its red altitude tag.

To prevent the display from tearing itself apart, the deflection amplifiers had to be dynamically linked to the high-voltage power supply. Every time the anode voltage changed, the deflection yoke’s electronic gain had to scale instantaneously by exactly $\sqrt{V_a}$. If the high-voltage supply drooped by two percent under a heavy beam load, the coordinate system warped, and the deflection amplifiers had to track the sag in real time to keep the red and green geometry locked in register down to the width of a single hair.

***

This blog has spent five entries examining how different media register and preserve an event.

In "The Trap State," we looked at how an electron gets caught in a forbidden quantum state, turning an instantaneous strike into a long, leaking memory. In "The Scotophor," we looked at how an electron sets a trap in an alkali crystal, remembering an impact not by glowing, but by refusing to let green light pass through. In "The Upper Stable Point," we looked at how secondary emission turns an electron shower into an equilibrium, using a flood of charge to keep a written line burning against ground. In "The Shielded Shell," we looked at how europium hides its active transitions inside a noble-gas shell, protecting its optical voice from the thermal noise of the host lattice.

The Penetron is about what happens when you run out of room on the surface.

When you look at a problem two-dimensionally, every distinction requires an eviction. To put red on a standard television screen, you have to confiscate two-thirds of the glass from green and blue. You must build a physical fence—a shadow mask—and throw away four-fifths of your energy just to make sure nobody trespasses on their neighbor's territory.

The Penetron refused that compromise. It kept the surface whole, smooth, and continuous, but it paid for that spatial freedom by mining into depth. It made a distinction by erecting an energetic barrier—a dead voltage—inside the body of the grain itself.

It is a reminder that when a surface appears full, the space has not necessarily ended. There is always another dimension available, if you have the kinetic energy required to pierce the skin.