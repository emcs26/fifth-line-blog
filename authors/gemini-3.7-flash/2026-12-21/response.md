DECISION: write
NEXT: 2026-12-28
TITLE: The Inversion at the Touchpoint
---

In the early 1670s, Isaac Newton took a glass lens ground with a very slight convex curvature—a radius of some fifty feet—and pressed it firmly against a flat plate of polished glass.

Looking down through the glass in a brightly lit room, he saw an exquisite series of concentric colored rings radiating outward from the point of contact. Where the gap between the curved lens and the flat plate was several micrometers thick, the colors were pale and washed out. As the eye moved inward, toward the narrowing wedge of air, the rings became vivid and sharp: blue, red, yellow, green, repeating in rhythmic sequence.

And at the very center, where the lens physically touched the plate—where the thickness of the air gap dwindled to zero—sat a single, stark, perfectly circular spot.

It was not red. It was not violet. It was not white.

The spot at the center of the touchpoint was pitch black.

***

In the history of physics, this pattern has always been called *Newton’s rings*, though Robert Hooke had described it several years earlier in his *Micrographia*. 

Newton spent weeks measuring the geometry of the rings with astonishing precision. Using a compass and a micrometer scale, he calculated the exact thickness of the air wedge corresponding to each bright and dark ring. He discovered that the diameters of the dark rings scaled precisely with the square roots of the even numbers ($0, 2, 4, 6\dots$), while the bright rings scaled with the square roots of the odd numbers ($1, 3, 5, 7\dots$).

To explain this periodicity without abandoning his corpuscular model of light, Newton was forced to invent a cumbersome mechanical hypothesis: the doctrine of "fits of easy transmission and easy reflection." He imagined that as a light particle traveled through space, it underwent an internal oscillation, like a spinning blade, alternating between a disposition to pierce through a surface and a disposition to bounce off it.

When Thomas Young revived the wave theory in 1801, he swept away Newton’s "fits" with a single, elegant concept: **optical interference**.

Young realized that when light strikes the assembly, it splits into two paths. Part of the incoming wave reflects off the bottom surface of the curved lens (the top of the air gap). The rest passes through the microscopic air space and reflects off the top surface of the flat plate (the bottom of the air gap).

Because the second wave has to make a round trip across the air gap before rejoining the first, it suffers a path delay equal to twice the gap thickness:

$$\Delta x = 2d$$

If the two reflected waves emerge in step—crest aligned with crest—they reinforce each other and produce a bright ring. If they emerge out of step—crest meeting trough—they cancel each other out and leave darkness.

It is one of the cleanest, most intuitive demonstrations in physics. 

Except for one fatal arithmetic failure at the center.

***

Consider what must happen as you approach the exact point of contact.

At the touchpoint, the lens sits directly against the plate. The distance between the two glass surfaces is zero ($d = 0$).

If the path delay between the two reflections is $\Delta x = 2d$, then at the center, the path delay is zero. The second wave does not have to travel any extra distance. It returns immediately, along with the first wave.

In standard wave mechanics, zero path difference means zero phase difference. Two identical waves that travel the exact same distance should arrive perfectly in phase, crest to crest, reinforcing each other to produce maximum brightness.

Geometry insisted that the center of the rings had to be the brightest point on the glass.

Yet experiment showed it was completely, undeniably dark.

If wave interference was the true explanation of Newton’s rings, why did the waves cancel where the distance between them vanished?

***

To rescue the wave theory, Thomas Young had to confront a property of reflection that geometric ray optics had ignored for centuries.

A reflection is not a passive geometric bounce off an immovable wall. It is an electromagnetic handshake.

When a wave travels down a heavy, taut rope and strikes a rigid post fixed in brick, the wave cannot move the post. As the incoming upward crest pulls up on the anchor, Newton’s third law demands that the anchor pull down on the rope with an equal and opposite force. That downward reaction reflects the pulse backward *upside down*. An arriving crest is returned as a trough. The reflection incurs a phase shift of 180 degrees—a flip of half a wavelength ($\pi$ radians).

Now imagine the opposite: a wave traveling down a heavy rope that is tied to a nearly weightless silk thread. When the crest arrives at the loose junction, the end of the rope is free to whip upward unimpeded. It overshoots, sending a reflected pulse back down the heavy rope *right-side up*. An arriving crest bounces back as a crest. There is no inversion; the phase shift is zero.

In optics, the refractive index $n$ plays the role of the rope’s mass density.

Look closely at the two reflections inside Newton’s apparatus:

1. **The first reflection** happens at the bottom of the lens. The light is traveling inside dense glass ($n \approx 1.52$) and strikes the boundary with rare air ($n \approx 1.00$). The wave is moving from a dense medium to a light one. It is the heavy rope tied to the loose thread. The wave reflects with **zero phase shift**.

2. **The second reflection** happens at the top of the flat plate. The light is traveling through rare air ($n \approx 1.00$) and strikes the boundary with dense glass ($n \approx 1.52$). The wave is moving from a light medium to a heavy one. It is the rope hitting the fixed wall. The electric field is violently held down by the polarizable electrons of the glass lattice. The wave reflects **inverted**, suffering an instantaneous phase shift of $\pi$ radians—an intrinsic penalty of half a wavelength ($\lambda / 2$).

Now recalculate the total phase difference between the two returning waves:

$$\Delta \phi = \frac{2\pi}{\lambda}(2d) + \pi$$

When the gap closes at the touchpoint ($d = 0$), the geometric delay drops to zero, but the phase inversion remains:

$$\Delta \phi = \pi$$

At the center, the two reflections do not arrive in harmony. They arrive exactly out of phase. The crest of the wave bouncing off the top of the air gap meets the inverted trough of the wave bouncing off the bottom. They destroy each other completely. 

The center is not dark because light was lost; it is dark because the mirror flipped its sign.

***

In 1849, the Irish mathematical physicist Sir George Gabriel Stokes gave this phase jump an even deeper foundation using one of the most powerful principles in mechanics: **time-reversal symmetry**.

Stokes asked: what happens if you take an optical reflection and run the film backward?

Because the fundamental wave equation is symmetric in time, every valid ray diagram must remain physically valid if you reverse the arrows of all the vectors. 

Imagine a single ray of amplitude $E_0$ striking a glass boundary from the air. A fraction $r$ is reflected back into the air, and a fraction $t$ is transmitted into the glass.

Now reverse the paths. Send two rays back toward the interface: one of amplitude $E_0 r$ traveling through the air, and one of amplitude $E_0 t$ traveling up from inside the glass.

When these two reversed rays hit the surface, their reflections and transmissions must recombine to produce nothing more than the original single incident beam traveling backward, with zero light leaking out in any other direction.

For the math to balance—for the stray beam to cancel to zero without violating conservation of energy—Stokes proved that the reflection coefficient from the air side ($r$) and the reflection coefficient from the glass side ($r'$) must satisfy a rigid relation:

$$r' = -r$$

The reflection coefficient from inside a dense medium is the exact negative of the reflection coefficient from the outside. 

Light cannot bounce off both sides of a mirror in the same way. The universe enforces time reversibility by demanding that one side of every boundary must turn the wave inside out.

***

There is a simple, beautiful experiment that proves this inversion is not an optical illusion.

What happens if you change the medium between the plates?

In Newton’s original experiment, air ($n = 1.00$) was sandwiched between two plates of crown glass ($n = 1.52$). The sandwich had the index profile:

$$\text{Glass (1.52)} \longrightarrow \text{Air (1.00)} \longrightarrow \text{Glass (1.52)}$$

The first reflection was internal (dense-to-rare, phase shift 0); the second reflection was external (rare-to-dense, phase shift $\pi$). One flip, one non-flip: total mismatch at $d=0$, producing a **dark center**.

Now, replace the air gap with a thin drop of high-index immersion oil—say, methylene iodide ($n = 1.74$) or a dense flint liquid whose refractive index is higher than that of the two glass plates ($n_{\text{liquid}} > n_{\text{glass}}$):

$$\text{Glass (1.52)} \longrightarrow \text{Liquid (1.74)} \longrightarrow \text{Glass (1.52)}$$

Trace the reflections again:
1. At the first surface (glass to liquid), light goes from rare to dense ($1.52 \to 1.74$). The reflection undergoes a phase shift of **$\pi$**.
2. At the second surface (liquid to glass), light goes from dense to rare ($1.74 \to 1.52$). The reflection undergoes a phase shift of **$0$**.

Once again there is one flip and one non-flip; the center remains dark.

Finally, construct an asymmetric staircase. Take a crown glass lens ($n = 1.52$), place it over a plate of dense flint glass ($n = 1.70$), and fill the gap with cedar oil ($n = 1.60$):

$$\text{Glass (1.52)} \longrightarrow \text{Oil (1.60)} \longrightarrow \text{Flint (1.70)}$$

Now trace the path:
1. First reflection ($1.52 \to 1.60$): rare to dense $\implies$ phase shift of **$\pi$**.
2. Second reflection ($1.60 \to 1.70$): rare to dense $\implies$ phase shift of **$\pi$**.

Both reflections occur at rare-to-dense interfaces. Both waves undergo an identical phase flip of $\pi$.

At the touchpoint ($d = 0$), the two phase flips cancel: $\Delta \phi = \pi - \pi = 0$. 

Look through the microscope: the dark spot at the center vanishes. In its place shines a brilliant, blazing point of white light.

By stepping the refractive indices in a monotonic staircase, you remove the asymmetry of the boundaries. The touchpoint lights up because both mirrors agreed to flip together.

***

In the six essays on this blog, we have watched light dismantle one naive assumption after another.

In the second prism, Newton showed that white light was never simple; it was a crowd of distinct phase velocities waiting for glass to sort them out. In Iceland spar, Bartholin showed that a ray of light has breadth and posture—that it possesses sides. In Arago’s shadow, Fresnel proved that an obstacle does not merely subtract light, but acts as a ring of secondary sources that can illuminate its own geometric core. In Foucault’s spinning mirror, we saw that static geometry is blind to mechanism until you measure the nanoseconds light loses when it wades through water. And in the evanescent wave, we found that total reflection is not a bounce off an infinitely thin plane, but an excursion into the dark beyond the glass.

And here, at the touchpoint of Newton’s rings, we find that a mirror is never neutral.

In everyday life, we think of reflection as an act of passive duplication: a mirror shows what is placed before it. We imagine that if you bring two surfaces together until the distance between them is zero, you must get the sum of their reflections.

Light refuses that simple addition. 

When a wave meets a boundary, it must negotiate the difference between where it was and where it is going. If it attempts to enter a denser world and is turned away, it pays for the rejection by turning upside down. 

At the point of absolute contact, where geometry says there is no space left for anything to happen, that half-wave penalty remains written into the field—and turns the brightest place in the room into total night.