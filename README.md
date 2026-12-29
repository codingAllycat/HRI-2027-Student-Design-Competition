# Mockingbird: A Robot Turning Subway Non-Places into Places

**We designed a robot that approaches subway riders, invites them to draw, and decorates the station with the collected drawings, turning a space people only pass through into a "place."**

It is translated from "README_korean.md"

[Submitted paper (PDF, 4 pages)](paper/Mockingbird_HRI2027_SDC_submission.pdf) · [한국어 README](README_ko.md) · [HRI 2027 Student Design Competition](https://humanrobotinteraction.org/2027/student-design-competition/) (theme: *Robots in Public Spaces*)

I worked on this project with two teammates (a team of three) for the HRI 2027 Student Design Competition.

<p align="center">
  <img src="figures/teaser_wide.jpg" width="85%"><br>
  <em>Left: the Mockingbird prototype, with a bird perched on an easel-shaped body. Right: the miniature platform used to test approach and navigation.</em>
</p>

## Result

**Rejected.** Each of the two reviewers gave the paper 16 out of 25. Theme fit was rated well. The main criticisms were that the analysis of the space did not lead to a convincing interaction design, and that the implementation effort was high for the expected benefit.

| Criterion (out of 5) | Reviewer 1 | Reviewer 2 |
|---|:---:|:---:|
| Theme fit and public-space context | 4 | 4 |
| Interaction design quality | 3 | 3 |
| Design process and rationale | 3 | 2 |
| Deployment realism | 3 | 4 |
| Users and stakeholders (ethics, accessibility, and inclusion) | 3 | 3 |
| **Total** | **16 / 25** | **16 / 25** |
| Overall recommendation | 3 (on the fence or unsure) | 2 (inclined to reject) |

**Strengths**

- A subway platform, which alternates between hectic train arrivals and boredom in between, is an interesting setting that fits the theme well. (Reviewer 1)
- The distinction between places and non-places helps define the problem objectively. (Reviewer 2)
- The robot and the interaction are user-friendly with a low barrier to entry, and the behavior of approaching people who show initial interest is well thought out. (Reviewer 2)

**Criticisms**

- **Interaction:** The paper addresses civil engineering and spatial planning more than human-robot interaction. It states the problems of a slow-moving robot in a hectic environment but offers no convincing solution. (Reviewer 1)
- **Design process:** The paper mostly lists challenges and requirements rather than comparing alternatives. (Reviewer 1)
- **Link between the space and the robot:** Conditions such as 80 dB noise, 2.24 m wide walkways, and accessibility are not sufficiently reflected in the robot's appearance and behavior. (Reviewer 1)
- **Effort versus outcome:** Making the proposed behaviors robust would require significant compute, so the value gained is low for the effort involved. (Reviewer 2)
- **Need for a robot:** If the goal is a touchscreen for drawing, a mobile robot may be overkill, and a static device could achieve similar behavior. (Reviewer 2)

**Reflection**

- I thought the HRI 2027 judging criteria valued only how the robot interacts with people in a public space and gave minimal weight to the technical side. I believed that the paper flowed well and contained everything it needed, but I did not clearly understand what the conference was asking for.
  Because this was my first time writing a paper, I think I relied too heavily on what other papers covered and how previous winning entries were structured. During the literature review, I assumed that the conference would not consider the technical side important, so I focused too much on analyzing the place.

## Problem and Motivation

Making a robot fit into society is as important as building it. However sophisticated a robot is, it will struggle to operate in society if it behaves in ways that are dangerous to people or that people cannot understand.

## Approach

### 1. Choosing the place and the goal

The New York City subway is perceived as unsanitary and dangerous, and people tend to be bored while waiting for trains. We expected that turning the subway into a space where people communicate would make riders feel safer, and that this change in perception could in turn lead to improvements in the environment itself.

Our site is the **R line platform at Jay St–MetroTech** in Brooklyn. We calculated train headways from the MTA timetable to shortlist stations with long waits, then chose the one with the most riders.

### 2. Why a robot?

A person could also mediate communication between people. However, we thought a robot could do this better because it can work without prejudice and without getting tired. Unlike a fixed kiosk, a robot can also approach people first and start the interaction.

### 3. How we approached the problem

We read HRI papers on cases similar to ours, as well as last year's winning papers. We concluded that most of them focus less on technical analysis and more on analyzing the characteristics of a place and planning how the robot should move to suit them. Following this approach, we surveyed the platform on site, designed the robot, and ran a mock demonstration and survey with 12 people near the station.

<p align="center">
  <img src="platform-plan/jay_st_r_platform_final_full.png" width="85%"><br>
  <em>Platform plan based on our own on-site measurements. Green areas are where the robot can move, and the orange star marks its safe region.</em>
</p>

## My Contributions

- Proposed the initial idea of what kind of robot would operate in what kind of place, and developed it further.
- Read a range of HRI papers and identified what they had in common.
- Surveyed people in New York City.
- Studied the layout of the subway platform in person and turned it into a plan image.
- Wrote the Korean draft of the paper, revised it based on my teammates' feedback, and submitted the final paper.

**Teammates:** built the robot prototype, filmed the demo footage, and produced the final submission video

## Limitations

- The team members were in different locations, so we never met in person and collaborated only online.
- We built only a simple robot that is not suitable for real deployment.
- We judged that the competition valued human-robot interaction over technical implementation. In trying to explain that interaction, however, we described the space in too much detail and left the robot's behavior quite abstract.

## Lessons Learned

- I thought the length and flow of the paper were appropriate for a preliminary-round submission, but I did not accurately judge what the conference session emphasized.
- I assumed that the session did not emphasize the technical side, so I skipped those parts when reading HRI papers.

## Repository Structure

| Folder | Contents |
|---|---|
| [`paper/`](paper/) | Submitted paper |
| [`figures/`](figures/) | Robot, miniature platform, and drawing UI screens |
| [`station-selection/`](station-selection/) | Headway analysis code and station selection data |
| [`platform-plan/`](platform-plan/) | Platform measurement data and plan-drawing code |

We used generative AI to write the headway calculation code, draw the platform plan from our measurements, arrange the figures, and translate and edit text. The team decided on and checked the selection criteria, data sources, and measurements.
