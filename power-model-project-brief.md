# Spacecraft Power Model: Hobby Project Brief

## What this is

A small, self-paced project: build a tool that models the electrical power system of a satellite and shows whether it has enough power to do its job. It is a good taste of the kind of problem aerospace engineering teams solve with software, and it would be really cool to see what comes out of it. It's cool that you're interested in poking at this in your own time.

This brief describes **what** the tool should do. **How** it is built (language, structure, file formats, libraries) is entirely open. Python is a good default. Using AI coding tools such as Claude is encouraged; they are used every day in this line of work. One quote I heard a while back about using AI on jobs is "You can outsource your thinking, but you can't outsource your understanding". Keep that in mind if diving in with AI.

## The problem

A satellite makes power with solar arrays and stores it in a battery. Every component on board draws power, and how much depends on what the satellite is doing at that moment. For part of every orbit the Earth blocks the sun (eclipse) and the satellite runs on battery alone.

The question the tool answers:

> **Given this spacecraft and this plan of activities, does the battery stay healthy the whole time?**

At its heart this is bookkeeping: at each moment, energy into the battery is what the arrays generate minus what the components consume.

## The example mission

- An Earth-imaging satellite, roughly 100 kg.
- Circular orbit, about 500 km altitude, equatorial orbit. Altitude should be an input that can be changed. The orbit type only matters if the visualizer in Stage 3 is built.
- Keep the sun simple: fixed, very far away, in the plane of the orbit. The satellite is in sunlight on one side of the Earth and in shadow behind it. Higher altitude means less of the orbit is in shadow.
- The satellite spends most of its time pointing its arrays at the sun and charging. Now and then it turns to take a picture, processes that picture on board, and later turns to send it to a ground station.

## What the tool should do

### Stage 1: the core

1. **Describe a spacecraft.** A set of components, each with one or more modes and a power draw for each mode. Plus a solar array (how much it generates) and a battery (how much it stores).
2. **Describe scenarios.** A scenario defines what the spacecraft is doing at any given time, and therefore which mode each component is in. It should be easy to write a new scenario without changing code. We would typically look at a couple different scenarios
   - **Basic**: super simple to demonstrate the tool is working properly
   - **Easy**: very simple activities, comfortably power positive.
   - **On the edge**: pushes the spacecraft as hard as possible while just barely staying power positive.
   - **Too much**: too demanding. The battery drains and the spacecraft dies.
3. **Run it.** Step through time over one or more orbits, tracking sunlight and eclipse, power generated, power consumed, and battery state of charge.
4. **Show the results.** Plots of battery state of charge, solar array power, and total load over time. A short summary: lowest state of charge reached, and whether any limit was broken.
5. **Run from the command line** with the spacecraft and scenario supplied as files.

### Stage 2: make it interactive

- A simple dashboard where inputs can be changed and the scenario re-run on the spot with updated analysis output.
- It would be cool to be able to compare different runs.

### Stage 3: make it visual

- A visualizer that shows what is happening: the satellite going around the Earth, when it is in sunlight or shadow, and what it is doing.
- This doesn't really affect the results, but it makes having an intuition about what is going on really useful. 

## Something to think through: solar power

When the satellite turns to take a picture or downlink while it is in sunlight, it can no longer point its arrays perfectly at the sun, so less solar power is available. Be sure to factor that in. A few ways to handle it, from simple to detailed:

- **Simplest**: any time the satellite is not sun-pointing, assume the arrays make zero power. This is the worst case, and a perfectly good place to start.
- **In between**: assume a fixed fraction of full power for each activity.
- **Most detailed**: work out the actual angle between the arrays and the sun and apply the cosine loss (see glossary). This pairs naturally with the Stage 3 visualizer.

## Questions the finished tool should be able to answer

- On a quiet orbit with no imaging or downlink, does the battery fully recover?
- How many imaging and downlink passes can fit in one orbit before the battery hits its lower limit?
- What does a scenario that kills the battery look like?

## Knowing the answers are right

It should be possible to show how the results were checked. One good way: set up a case simple enough to work out by hand (constant load, one orbit) and confirm the tool gives the same answer.

## Starter kit

Everything below is a starting point. Change any of it.

### Typical activities

- **Charging**: arrays pointed at the sun, everything else quiet. The default state.
- **Imaging**: the whole spacecraft turns to point the camera at a ground target, so the arrays are no longer pointed at the sun and make less power.
- **Processing**: right after an image is taken, the camera turns off and the onboard processor works on the picture. The arrays can point at the sun again.
- **Downlinking**: antenna pointed at a ground station, radio transmitting. As with imaging, the arrays are no longer pointed at the sun.
- **Slewing** is the turn between activities, for example from charging to imaging and back. It is a short transition rather than an activity of its own, and the reaction wheels work hardest during it.

### Power source and storage

- **Solar array**: 200 W when pointed directly at the sun, less when not pointed directly at the sun, 0 W in eclipse.
- **Battery**: 500 Wh capacity. Keep it above 30% charge; below that, treat the spacecraft as dead.

### Example components (power draw in watts)

Not every component uses every level; a dash means that level is not used.

| Component       | Off / idle | Low | Medium | High | Notes                                                   |
| --------------- | ---------- | --- | ------ | ---- | ------------------------------------------------------- |
| Flight computer | 10         | 15  | 20     | 25   | Never fully off                                         |
| Reaction wheels | 0          | 2   | 20     | 40   | Low holding steady, medium slow slew, high fast slew    |
| Star tracker    | 0          | 5   | -      | -    | Tells the spacecraft where it is pointing               |
| GPS receiver    | 0          | 3   | -      | -    | Tells the spacecraft where it is in 3D space            |
| Camera          | 0          | 10  | -      | 60   | Low warming up, high imaging                            |
| Data processor  | 0          | 20  | 50     | 80   | Runs right after each image                             |
| Radio           | 2          | 8   | -      | 90   | Low listening, high transmitting                        |
| Heaters         | 0          | 10  | -      | -    | Off in sunlight, on in eclipse                          |

### Glossary

Components:

- **Solar array**: the panels that turn sunlight into electrical power.
- **Battery**: stores energy from the arrays so the spacecraft can run in eclipse and during high-power activities.
- **Flight computer**: the main computer that runs the spacecraft.
- **Reaction wheels**: spinning wheels inside the spacecraft that turn it without using fuel.
- **Star tracker**: a small camera that looks at the stars to work out which way the spacecraft is pointing.
- **GPS receiver**: works out where the spacecraft is, the same way a phone does.
- **Camera**: the payload; takes the pictures of the ground.
- **Data processor**: a second computer that turns raw pictures into something worth sending down.
- **Radio**: receives commands from the ground and transmits pictures and status back.
- **Heaters**: keep components from getting too cold in the Earth's shadow.

Other terms:

- **Eclipse**: the part of the orbit where the Earth blocks the sun.
- **Watt (W) and watt-hour (Wh)**: watts measure power, how fast energy is used or made. Watt-hours measure energy, how much is stored. Running a 50 W load for 2 hours uses 100 Wh.
- **State of charge**: how full the battery is, as a percentage.
- **Power positive**: over a stretch of time, the arrays make at least as much energy as the spacecraft uses, so the battery ends no lower than it started.
- **Cosine loss**: a solar array makes full power only when it faces the sun squarely. Tilted away, its output drops with the cosine of the tilt angle: 100% facing the sun, 50% at 60 degrees, zero at 90 degrees.
- **Slew**: rotating the spacecraft to point somewhere new.
- **Downlink**: sending data from the spacecraft to the ground.
- **Ground station**: the antenna on Earth that receives the downlink.
- **Equatorial orbit**: an orbit that stays over the Earth's equator.

I'm happy to help out with anything you've got questions on. 
