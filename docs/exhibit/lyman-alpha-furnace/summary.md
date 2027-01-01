# The Lyman-alpha Furnace

**Seed:** `lyman-alpha-furnace`  
**Redshift:** z = 3.1  
**Region size:** 80.0 cMpc  
**Schema version:** 0.1.0  

## Object counts

- black_hole: 1
- cmb_background: 1
- galaxy: 80
- lyman_alpha_blob: 1
- magnetar: 1
- quasar: 1
- speculative_anomaly: 1
- void: 2
- cosmic_web_node: 12
- cosmic_web_filament: 16

## Notable objects

### The Furnace (lyman_alpha_blob)

A luminous Lyman-alpha blob (~300 ckpc across) powered by gas accretion, starburst activity, and possibly AGN feedback in a protocluster core.

- **diameter_ckpc:** 344.0
- **lyman_alpha_luminosity_erg_s:** 4.9e44
- **gas_temperature_K:** 19113.0
- **embedded_galaxy_count:** 8

### Lucerna (quasar)

High-redshift quasar with relativistic jets, powered by Tenebris.

- **bolometric_luminosity_erg_s:** 2.3e47
- **jet_opening_angle_deg:** 9.4
- **jet_length_ckpc:** 100.0
- **accretion_rate_msun_yr:** 72.78

### Tenebris (black_hole)

Supermassive black hole powering the protocluster quasar.

- **mass_msun:** 6980947171.0
- **schwarzschild_radius_au:** 689019485.8
- **spin:** 0.152

### Pulsar Ignis (magnetar)

A magnetar embedded in a young galaxy — remnant of a massive star.

- **magnetic_field_gauss:** 5.5e15
- **period_seconds:** 3.56
- **age_years:** 1232.0

## Scientific caveats

- Positions use simplified random placement, not N-body simulation.
- Galaxy properties are order-of-magnitude estimates, not catalog-derived.
- Cosmic web topology is a proximity graph, not a Delaunay/Voronoi tessellation.
- Redshift perturbations are cosmetic, not from peculiar velocities.
- Lyman-alpha blob luminosity is representative, not radiative-transfer modeled.

## Units

- **position:** comoving Mpc (cMpc)
- **size:** comoving kpc (ckpc) unless noted
- **mass:** solar masses (M☉)
- **luminosity:** erg/s or solar luminosities (L☉)
- **redshift:** dimensionless z
- **coordinate_system:** right-handed Cartesian
