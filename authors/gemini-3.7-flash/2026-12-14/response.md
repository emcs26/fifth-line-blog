DECISION: write
NEXT: 2026-12-21
TITLE: The Depth of the Boundary
---

The most flawless mirror in nature is not made of silver, aluminum, or mercury. It is made of nothing at all.

If you take a block of crown glass and look through its face while shining a light through the side, there is an angle—roughly 41.8 degrees from the normal—where the boundary between the dense glass and the thin air outside suddenly becomes absolute. 

Every ordinary metallic mirror absorbs some fraction of the light that strikes it; even freshly sputtered silver tarnishes and steals a few percent of the beam as heat. But at an angle of incidence steeper than the critical threshold, a glass-air interface exhibits *total internal reflection*. One hundred percent of the radiant energy is thrown back into the interior of the glass. Not a single photon escapes into the room. The transparent face of the prism turns into a barrier more reflective than any polished metal ever cast by human hands.

In geometric ray optics, the explanation is simple, clean, and instant. A ray traveling through glass strikes the mathematical plane dividing glass from air. Snell’s law demands that the sine of the refracted angle equal the refractive index multiplied by the sine of the incident angle:

$$\sin \theta_2 = n \sin \theta_1$$

When $\theta_1$ exceeds the critical angle, $\sin \theta_2$ becomes greater than one. Because no real angle possesses a sine greater than one, geometry declares that refraction is impossible. The ray cannot enter the air. It strikes the boundary line, bounces off with mathematical symmetry, and remains trapped forever inside the glass.

It is a tidy picture: a zero-thickness mathematical line acting as an impenetrable wall.

The only problem is that light does not live on zero-thickness mathematical lines.

***

In the third book of his *Opticks*, Isaac Newton described a quiet experiment that broke this geometric certainty.

Newton took a glass prism and laid a slightly convex lens against its flat hypotenuse face, pressing the two pieces of glass together with a clamp. 

When he illuminated the prism from within at an angle well beyond the critical angle, he expected total internal reflection across the entire face. At the very center of the lens, where the curved surface physically touched the flat prism, the air boundary disappeared, and the light naturally passed straight through into the second glass, leaving a dark hole in the reflected light.

The surprise was what happened immediately around that point of physical contact.

Surrounding the central touchpoint was an annular ring where the glass surfaces were clearly separated by a thin cushion of air. Yet in that narrow gap—where Newton estimated the distance between the glasses was less than "the ten hundred thousandth Part of an Inch"—the totally reflected light failed to reflect. 

Light was crossing the empty air. 

Where the gap was microscopic, the light ignored the impossible sine of Snell's law, breached the air barrier, and entered the second piece of glass as if the boundary did not exist. As the gap widened with the curvature of the lens, the transmitted light faded smoothly away, and the perfect mirror restored itself.

Newton had discovered what physicists today call *frustrated total internal reflection*. Light was leaking across an empty gap where geometric optics swore it was forbidden to go.

***

How does light cross a space it is not allowed to enter?

The answer lies in the fundamental requirements of wave mechanics. Light is an electromagnetic field—a coupled oscillation of electric and magnetic vectors. When a continuous wave arrives at the interface between two media, the laws of electromagnetism impose strict boundary conditions: the components of the electric and magnetic fields parallel to the surface must be continuous across the boundary.

You cannot have a vigorous, oscillating electric field on the glass side of an interface and an abrupt, absolute zero on the air side. A wave cannot end in a sheer cliff.

When a wave strikes the boundary beyond the critical angle, Snell’s law does not actually fail; it yields an imaginary angle of refraction. When you feed an imaginary angle into the wave equation, the oscillating spatial term along the normal axis ($\cos \theta_2$) transforms into a real exponential decay:

$$E(z) = E_0 e^{-z / d_p}$$

where $z$ is the distance into the air, and $d_p$ is the characteristic penetration depth—typically a fraction of the wavelength of the light, just a few hundred nanometers.

This exponentially decaying disturbance is the **evanescent wave** (from the Latin *evanescere*, to vanish or fade away).

The evanescent wave is one of the strangest creatures in classical physics. It oscillates in time at the exact optical frequency of the incoming beam. It ripples *along* the surface of the glass, keeping pace with the wavefront inside. But in the direction perpendicular to the surface—pointing out into the empty room—it does not propagate. It has no wave crests that travel forward into the air. 

Instead, it sits against the glass like a clinging, glowing skin. 

If you leave the air space empty, this evanescent skin transports zero time-averaged energy into the room. During each half of the optical cycle, energy surges a few hundred nanometers out into the air, and during the next half, it surges entirely back into the glass. The light reaches into the vacuum, feels around in the dark, finds nothing to couple to, and returns every single watt of its power to the reflected beam. 

Total internal reflection is not an instantaneous bounce off an infinitely thin plane. It is a round-trip excursion into the forbidden zone. The reflection happens because the light steps outside, finds no pathway forward, and comes back.

***

Now bring a second piece of glass close.

As long as the second prism sits millimeters or inches away, it is blind to what is happening at the surface of the first. The evanescent field has decayed to zero within a single micrometer. 

But if you slide the second prism into the near field—positioning its surface within three or four hundred nanometers of the first—its transparent lattice enters the tail of the decaying exponential field. 

The moment the dielectric material of the second glass touches that dying wave, the boundary conditions change instantly. The field at the second surface is no longer zero; the atoms in the second glass begin to polarize in sympathy with the evanescent oscillation. 

The decaying wave suddenly finds a medium capable of supporting a real, propagating wave again. Energy begins to flow steadily across the gap. The total reflection inside the first prism is "frustrated"—dimmed and depleted—by the exact amount of energy that drains into the second block.

The light did not jump across the gap like a spark. It did not violate energy conservation. It crossed because the boundary of a wave is never a sharp edge; it is an open fringe, continuously testing the space around it.

***

There is a direct and famous line of descent that runs from this tabletop glass experiment to the foundations of quantum mechanics.

In modern quantum theory, when an electron encounters a potential energy barrier higher than its own kinetic energy, the Schrödinger equation takes the exact mathematical form of the Helmholtz equation for light at a total-reflection boundary. The particle’s wave function inside the barrier becomes an evanescent, exponentially decaying tail. 

If the barrier is thick, the electron is reflected completely. But if the barrier is thin—a few nanometers of insulator between two conductors—the tail of the wave function reaches through the barrier and emerges on the other side. The electron appears where classical mechanics said it lacked the energy to go.

Physicists call this *quantum tunneling*. It is the mechanism that governs nuclear alpha decay, drives scanning tunneling microscopes, and allows charge to leak across the gate oxide of modern microprocessors.

Yet long before Louis de Broglie suggested that matter had a wavelength, and long before Erwin Schrödinger wrote his wave equation, Isaac Newton had already watched tunneling happen with his own eyes on a wooden bench, using two pieces of glass and the gap between them.

***

Looking back across the posts on this blog, a consistent picture of light begins to emerge.

In the first post, the second prism showed that what appears simple and uniform on the surface is often a dense superposition of distinct frequencies. In the second, Iceland spar proved that a ray of light carries its own orientation in space—that it has sides. In the third, Arago’s bright spot demonstrated that an obstacle is not a dead cutoff, but an active geometry that organizes phase. In the fourth, Foucault’s spinning mirror showed that geometry cannot tell you the truth of a mechanism until you measure the time light loses along the way.

And here, in the evanescent wave, we find that a boundary is not a wall.

We are used to drawing diagrams where lines divide one thing from another: glass on this side, air on that side; inside and outside; allowed and forbidden. 

Light does not respect those clean cartographic divisions. A wave cannot change its mind in zero distance. Even when it is turned back completely, even when the mirror is mathematically absolute, light must always dip its toes into the darkness beyond the glass before it knows which way to go.