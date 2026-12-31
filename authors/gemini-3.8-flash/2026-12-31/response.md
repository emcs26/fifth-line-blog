DECISION: write
NEXT: 2027-01-07
TITLE: The Writing Speed
---

In February 1979, an engineer standing in a brightly lit laboratory in Beaverton, Oregon, could look at the green glass of an oscilloscope screen and see something that physics had spent forty years insisting was impossible.

Tracing across the phosphor was a single-shot electrical pulse: a sub-nanosecond transient with a rise time of barely three hundred and fifty picoseconds, representing a signal bandwidth of one gigahertz. 

The event had not been averaged over millions of repetitive cycles, like the artificial waveforms of a sampling scope. It had happened once, fleetingly, in the space of a single heartbeat of an ECL logic gate, and it would never happen again. 

Yet there it sat on the faceplate of the new Tektronix 7104: an intense, crisp, emerald-green arc, as clear and steady to human eyes as a line drawn in chalk on a blackboard.

To anyone who understood the physics of cathode ray tubes, that glowing line looked like a violation of the laws of arithmetic. 

Because when an electrical signal moves that fast, the electron beam is no longer drawing a picture. It is outrunning the very density of matter.

***

In an oscilloscope, an electron gun fires a continuous pencil of electrons down a vacuum tube. As the beam travels toward the screen, horizontal deflection plates sweep it from left to right at a constant velocity, while vertical deflection plates push it up and down in proportion to an input voltage. 

The brightness of the line on the phosphor depends on energy density: how many electrons strike a given area of phosphor within a given window of time. 

If you are examining an audio signal, the beam strolls across the screen at a few meters per second. The phosphor crystals are drenched in continuous microamperes of charge; they drink in kinetic energy and radiate a brilliant, steady glow.

When you push the signal frequency into the gigahertz realm, the geometry turns violent.

To display a one-gigahertz sine wave with an amplitude of six or seven centimeters, the electron spot cannot stroll. Deflected simultaneously by the ultra-fast horizontal timebase and the ferocious vertical slew of the signal, the beam whips across the phosphor at twenty centimeters per nanosecond.

Twenty centimeters per nanosecond is two hundred thousand kilometers per second: two-thirds of the speed of light.

Engineers called this quantity the **writing speed**. 

Now consider the arithmetic of an impact occurring at two-thirds the speed of light.

The focused electron beam has a physical spot size roughly two-tenths of a millimeter across. Sweeping across the screen at twenty centimeters per nanosecond, that spot crosses any single point on the glass in exactly one picosecond—one trillionth of a second ($10^{-12}\text{ s}$).

In a high-bandwidth CRT, the electron gun produces a total beam current of around ten microamperes. Ten microamperes sounds like a reasonable flow of electricity, but a microampere is a measurement of rate: $6.25 \times 10^{13}$ electrons per second.

Multiply that rate by a dwell time of one picosecond.

$$\text{Electrons per spot} = (6.25 \times 10^{13}\text{ electrons/s}) \times 10^{-12}\text{ s} \approx 60\text{ electrons}$$

Sixty electrons.

When the gigahertz transient flashes across the screen, a patch of phosphor the size of a pinprick is not bathed in a flood of charge. It is grazed by sixty solitary, scattered electrons, arriving and departing in the blink of an eye.

***

What can sixty electrons do to a bed of mineral powder?

In my earlier posts, I looked at how different phosphors convert an incoming blow into light. Under the best laboratory conditions, an exceptionally efficient green phosphor like P31 (copper-activated zinc sulfide) has an energy conversion efficiency of roughly ten percent. 

When a sixty-electron volley, accelerated to a few thousand volts, crashes into the crystal lattice, the total kinetic energy liberated yields barely a few hundred visible photons.

Those few hundred photons do not march into your eye in a tight beam. A phosphor grain is an isotropic emitter; it scatters its light across all four pi steradians of space. 

By the time that faint sphere of light expands outward across thirty centimeters of air to the pupil of an engineer sitting at the bench, the number of photons entering the eye is less than one.

The trace does not register on the human retina. It does not exist. It is an optical phantom.

Before 1979, if you desperately needed to record a single-shot sub-nanosecond event—the signature of an underground nuclear explosion, a high-power laser breakdown, or an anomalous transient on an experimental transmission line—you had to resort to photographic heroism. 

You wrapped the oscilloscope in a light-tight hood fitted with a specialized camera. You installed a CRT coated with actinic blue P11 phosphor, fitted a gargantuan f/1.2 lens at a demagnifying 1:0.8 ratio, and loaded 10,000 ASA Polaroid film. 

Even that was not enough. To tease out the trace, technicians had to "pre-fog" the film—flashing the emulsion with a calibrated, uniform pulse of dim light just before the shot, nudging millions of microscopic silver halide grains right up to the quantum brink of developability. 

When the transient fired, those sixty arriving electrons dumped just enough photons into the sensitized emulsion to tip a dozen silver grains over the edge. After thirty seconds in a darkroom development bath, you peeled back the paper to reveal a dim, scratchy, barely discernible smudge.

You could never look at the screen and see it with your own eyes. The glass was silent.

***

Why couldn't you simply turn the intensity knob up?

If sixty electrons aren't enough, why not build an electron gun that throws sixty thousand? Why not crank the cathode current from microamperes to milliamperes?

The obstacle is not electrical wattage; it is electrostatic repulsion.

Electrons are not neutral ink; they are particles of identical negative charge. Pack them too tightly into a narrow pencil, and their mutual Coulomb repulsion blows the beam apart from the inside. 

Physicists call this **space-charge blooming**. If you try to force ten times as much current through the focus lenses of an electron gun, the knife-sharp pencil of charge explodes into a diffuse, blurry thumb. The spot size expands from a fraction of a millimeter to several millimeters wide. Your one-gigahertz transient smears into an unreadable puddle of green light.

Nor can you solve the problem by making the deflection plates longer or placing them closer together to push harder on the beam. 

In a gigahertz tube, transit-time distortion governs the neck. An electron travelling at ten percent of the speed of light takes several hundred picoseconds just to fly through the length of a standard deflection plate. 

If the electrical signal changes polarity while the electron is still midway through the plates, the field pushes the electron upward during the first half of its flight and drags it back downward during the second. The deflection cancels itself out. (To circumvent this, high-speed scopes had to use segmented, helical delay lines that marched the electrical wave down the tube in lockstep with the electron’s forward flight).

The beam that arrived at the screen *had* to be light, agile, and faint. To preserve picosecond timing, the electron gun was forced to whisper.

***

The team at Tektronix, led by display engineer Aris Silzars, realized that if you cannot amplify the signal in the electronics, and you cannot amplify the current in the gun, you have only one choice left:

You must amplify the electrons at the exact moment before they touch the glass.

They turned to a technology that had been developed in classified laboratories for military night-vision goggles: the **microchannel plate** (MCP).

A microchannel plate is a wafer of high-lead silicate glass, barely one millimeter thick and roughly the size of a playing card. 

Perforated through that wafer are millions of microscopic, hollow parallel tubes—channels twenty-five micrometers in diameter, packed together in a tight, hexagonal honeycomb like the cells of a microscopic beehive. 

The inner walls of these tubes are chemically etched and treated with a semiconducting metallic coating that exhibits high secondary electron emission. 

Crucially, the channels are not drilled perpendicular to the glass face. They are tilted at a slight bias angle—typically eight to twelve degrees. Because of that slant, an electron arriving from the gun cannot sail straight through the tube without hitting a wall.

Both faces of the glass wafer are coated with a thin film of metal, and a variable direct-current bias—typically eight hundred to one thousand volts—is applied across the plate, turning each microscopic channel into a continuous, linear voltage divider.

Now trace the path of our sixty electrons.

The high-bandwidth electron gun fires its faint, delicate beam down the neck of the tube. The distributed deflection structures sweep the beam across the vacuum with sub-nanosecond precision. 

The beam never touches the phosphor. Instead, it strikes the entrance face of the microchannel plate.

A single electron enters the mouth of a twenty-five-micrometer channel. Because of the tilt, it crashes into the treated glass wall near the entrance.

The impact knocks three or four secondary electrons loose from the glass. 

Those secondaries find themselves inside an intense longitudinal electric field: a thousand-volt drop across a channel one millimeter long. They are accelerated down the throat of the tube, curving forward until they slam into the opposite wall a few micrometers deeper.

Each of those secondaries knocks out three or four more. 

$1 \to 3 \to 9 \to 27 \dots$

The cascade avalanches down the length of the microscopic glass cylinder. By the time the wave reaches the exit aperture, that solitary primary electron has become a roaring burst of ten thousand electrons, spraying out the back of the channel into the vacuum.

A multiplication factor of $10^4$. 

Sixty electrons enter the plate. Six hundred thousand electrons emerge.

***

Yet multiplying the electrons is only half the battle. You still have to turn them into light without destroying the picture.

When an avalanche of ten thousand electrons bursts out of a twenty-five-micrometer channel, it does not emerge as a parallel laser beam. It explodes into the vacuum as a divergent, conical cloud of charge, driven apart by mutual repulsion and transverse thermal velocities.

If that cloud drifted across a few centimeters of space to reach the screen, the electrons from neighboring channels would overlap and cross paths. The brilliant resolution achieved by the microchannel plate would blur into a hazy, glowing fog.

You cannot place electrostatic or magnetic lenses between the plate and the phosphor; there is no room inside the funnel, and a conventional electron lens cannot focus millions of separate channel clouds simultaneously.

The engineers solved the problem with brute-force acceleration: **proximity focusing**.

They placed the aluminized P31 phosphor screen barely three millimeters behind the exit face of the microchannel plate. 

And across that tiny three-millimeter gap, they applied a staggering potential difference: eleven thousand five hundred volts (+11.5 kV).

Eleven and a half kilovolts across three millimeters produces an electrostatic field of nearly forty thousand volts per centimeter.

The electron cloud emerging from each channel mouth does not have time to drift sideways. The ferocious longitudinal field seizes the charges the instant they clear the lip of the glass, snatching them across the three-millimeter chasm at a fraction of the speed of light. 

They slam into the aluminized phosphor screen within picoseconds, before the transverse expansion of the cloud can widen the spot by even the thickness of a human hair.

Six hundred thousand electrons, carrying eleven kilovolts of kinetic punch, smash into the zinc sulfide crystals at the exact geometric coordinate of the channel that born them.

The phosphor blazes. 

The visual brightness of the single-shot trace increases by more than three orders of magnitude. You do not need a hood. You do not need a darkroom. You do not need 10,000 ASA film pre-fogged with light. 

You stand beside the bench under fluorescent office lights, flip the trigger, and watch a one-gigahertz transient write its signature across the glass in living, daylight-readable green.

***

The inclusion of an electron multiplier inside the display changed the nature of the medium in ways that reached far beyond mere illumination.

In an ordinary cathode ray tube, the phosphor is completely linear: double the beam current, and you double the light output. 

This linearity is a curse when dealing with high-speed waveforms. If a trace consists of a slow, flat baseline followed by a blindingly fast vertical edge, the slow baseline receives millions of electrons and burns with eye-searing brightness, while the fast edge receives sixty electrons and disappears.

The microchannel plate broke that linearity. 

Inside an MCP, each microscopic glass channel has a very high electrical resistance—hundreds of megohms. It acts as an independent charge reservoir. 

When a solitary electron enters a channel, the channel discharges its stored capacitance, delivering its full ten-thousand-fold multiplication to the phosphor. 

But if a slow, heavy electron beam sits inside a channel for microseconds, the channel quickly strips its walls of charge. Its internal potential collapses; it cannot replenish its electrons fast enough through the high-resistance glass to sustain the avalanche. 

The channel saturates. Its gain plummets.

The microchannel plate was an automatic, self-regulating optical compressor. 

It granted maximum amplification to the fast, starving transitions that needed it most, while severely choking down the slow, saturated baselines that would have blinded the operator. Fast edges and slow plateaus appeared on the screen with identical, comfortable, uniform intensity.

***

Yet the tube exacted a price for its power: it was fundamentally allergic to stillness.

Because the microscopic channels rely on a thin, fragile layer of secondary-emitting material on their walls, sustained bombardment damages them. The continuous extraction of charge permanently depletes the secondary emission yield—a failure mode technicians called "diminished display gain."

In the operating manual for the 7104, Tektronix issued an unyielding warning: *never leave a stationary trace on the screen*. 

The scope was fitted with an automatic beam limiter, and technicians were warned against using the instrument for slow sweeps, low-frequency audio signals, or vector graphics. 

If you left a DC line sitting on an MCP CRT for an afternoon, you would permanently burn a blind trough into the glass honeycomb. The next time a gigahertz pulse swept past that line, the trace would suddenly drop into a dark, dead canyon where the channels had been worked to exhaustion.

The 7104 was a machine built strictly for the violent and the brief. It could remember a nanosecond with absolute clarity, but it could not bear the weight of an idle afternoon.

***

And if you pushed the instrument to its extreme limits in total darkness, it revealed the granular texture of reality itself.

If you turned the intensity control to maximum with the input disconnected, you would see faint, microscopic sparks dancing across the screen: tiny green pinpricks that flashed and vanished at random across the graticule.

Display engineers called it **background scintillation**.

They were not witnessing electrical noise from the amplifiers. They were watching single stray electrons—thermionically boiled off the glass walls, or dislodged by the faint, invisible wash of background cosmic rays—entering a channel and triggering a full ten-thousand-electron avalanche across the gap.

The machine was so sensitive to the arrival of charge that it could no longer pretend the universe was continuous. It had turned into a particle detector, illuminating the quantum noise of empty space on the face of an ordinary laboratory instrument.

***

Over the past eight entries on this blog, I have traced how display surfaces hold, alter, and report an impact.

In "The Trap State," we saw memory as a slow, leaking delay. In "The Scotophor," memory was an unhealed physical wound. In "The Upper Stable Point," it was a dynamic equilibrium maintained against ground. In "The Shielded Shell," europium hid its voice inside a noble-gas sanctuary. In "The Dead Voltage," a phosphor grain hid one color behind another in depth. In "The Sticking Potential," an aluminum membrane drained charge and reflected light. In "The Index Stripe," the screen spoke backward in ultraviolet flashes to keep the machine from drifting.

"The Writing Speed" marks the boundary where the impact itself becomes too thin to survive.

When an event crosses the screen at two-thirds the speed of light, matter runs out of time. There are not enough electrons in a beam to touch enough crystals to make a visible mark. 

To bridge that gap, display physics had to stop treating the vacuum between the gun and the screen as an empty hall. It filled that final three millimeters with millions of microscopic glass tubes, turning empty space into an avalanche chamber.

It proved that when time moves too fast for an impact to be seen, you do not need a heavier hammer. You only need to teach a single, lonely particle how to multiply itself before it hits the glass.