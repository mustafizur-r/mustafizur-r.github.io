---
title: "Beyond Controllers: Exploring Spatial Stylus Interaction with Meta Quest and Apple Vision Pro"
slug: "spatial-stylus-interaction"
date: 2026-12-11
updated: 2026-12-11
author: "Md Mustafizur Rahman"
category: "AI & XR"
tags: [HCI, XR, MX Ink, Muse, Spatial Interaction, Annotation]
description: "A developer-oriented exploration of two platform-specific spatial styli, their interaction techniques, and research opportunities beyond drawing."
cover: "/media/blog/spatial-stylus-interaction.webp"
language: en
translation: null
featured: true
draft: false
---

The mouse transformed desktop computing by making pointing predictable. The touchscreen made direct manipulation accessible to millions of people. Spatial computing raises a different question: what should a precision input device look like when the object of interest is not a flat image, but a three-dimensional object that may be moving?

A tracked pen is an interesting answer. It brings a familiar grip to an unfamiliar interaction space. Its value is not that it replaces every controller or hand gesture, but that it can offer a dedicated way to express **where, when and how** a user intends to act.

## Two styli, two ecosystems

Logicool (Logitech internationally) offers MX Ink for Meta Quest and Muse for Apple Vision Pro. They are different products; Bluetooth pairing alone does not make their tracking systems interchangeable.

| | MX Ink | Muse |
| --- | --- | --- |
| Supported platform | Meta Quest 2, 3 and 3S | Apple Vision Pro |
| Software baseline | Quest OS v69 or later | visionOS 26 or later |
| Interaction | Tracked pen, pressure-sensitive tip and middle button | Tracked pen, force-sensitive button and tip |
| Developer route | OpenXR stylus profile; Unity, Unreal and WebXR resources | Game Controller, RealityKit and ARKit |

Both provide position and orientation tracking and pressure-related inputs. These capabilities are hardware and software features, not evidence that a pen is more accurate than every other input method. Performance depends on the task, tracking conditions, software implementation and user.

## Getting started on Meta Quest

For MX Ink, check that the headset software and application support the stylus. Charge the pen, then use the Meta Horizon mobile app's controller pairing screen to select the stylus. Logitech also documents pairing through the headset's device settings on Quest OS v77 and later. Follow its current pairing guide for the button sequence.

For a Unity prototype, the official MX Ink developer resources include sample drawing code and a pen model. Start by displaying the tracked tip, then create a ray from a calibrated tip transform. Use the stylus interaction profile to read input rather than assuming that a controller trigger and a stylus button have identical semantics.

A useful first application needs only four states: hover, select, draw and confirm. Show a visible cursor before commitment, render the drawing while the input is held, and make undo available. Pressure can modulate line width for freehand drawing; for a discrete selection, a threshold with hysteresis may be more reliable than treating every small pressure change as an event.

## Getting started on Apple Vision Pro

Muse is designed specifically for Apple Vision Pro. Put the device into discovery mode using the manufacturer's instructions, pair it in visionOS Bluetooth settings, and check the spatial accessory settings. Use an application that supports the pen; support is application-dependent.

Apple's developer examples describe using the Game Controller framework for input and RealityKit or ARKit for spatial anchoring. Keep platform-specific tracking and button code behind an input adapter. Then share the annotation data model and interaction logic across platforms, even if the implementations differ.

An important constraint is privacy: the ordinary visionOS system gaze interaction does not give applications a raw continuous eye-gaze stream. A comparison of gaze and pen interaction must therefore distinguish system-mediated gaze selection from head-direction pointing or any separately authorized research data. These are not equivalent measurements.

## From drawing to spatial annotation

The most interesting application is not necessarily drawing a line in empty space. It is attaching meaning to an object.

Consider a clinician observing a virtual person walking. A conventional annotation might contain a sentence such as “reduced knee flexion during swing.” A spatial annotation could additionally identify the knee, the relevant motion interval and the observation viewpoint. The pen could select the anatomical region, while a timeline records when the observation applies.

The underlying implementation could store a time interval, a body-local target, an impairment label and optional notes. A surface mark should move with the animated body instead of remaining fixed in world space. Bone-relative coordinates or a stable mesh correspondence can help, but each approach needs validation on deforming geometry.

The same idea extends beyond clinical work. A designer could mark a clearance issue on a moving mechanism; an instructor could annotate a difficult movement; collaborators could leave spatial notes on a shared model. In each case the essential feature is the relationship between the annotation and the object, not simply the appearance of a virtual stroke.

## A research experiment worth doing

A useful study could compare controller rays, pen rays and an appropriate gaze-based or hybrid method on static and moving articulated targets. Participants would select anatomical regions at defined motion phases, with target size, motion speed and viewpoint varied systematically.

The primary outcomes could include selection error, completion time, temporal error, false activations and correction frequency. Workload and comfort matter as well: a precise method is not automatically a useful method if it causes fatigue or interrupts observation. The study should also separate the effects of input modality from headset differences. A within-platform comparison is preferable when the required methods are available; a cross-platform comparison needs explicit treatment of hardware and tracking as confounds.

## Closing perspective

The promise of a spatial pen is not that it makes XR resemble paper. It is that a familiar action can become a precise, persistent record of a user's intent in three-dimensional space. That is an HCI opportunity with implications for design, education and clinical research. Whether it improves a real workflow remains an empirical question.

### Further reading

- [Logitech MX Ink product specifications](https://www.logitech.com/en-us/products/vr/mx-ink-mr-stylus.914-000085.html)
- [MX Ink developer guide](https://logitech.github.io/mxink/)
- [MX Ink pairing and controls](https://logitech.github.io/mxink/GetStartedWithStylus.html)
- [Logitech Muse announcement and capabilities](https://news.logitech.com/press-releases/news-details/2025/Logitech-Muse-the-Digital-Pencil-for-Apple-Vision-Pro-Launches-October-22nd/default.aspx)
- [Apple: connecting spatial accessories](https://support.apple.com/en-ie/guide/apple-vision-pro/tan7a3f2c9d3/visionos)
- [Apple Developer: spatial accessory input](https://developer.apple.com/videos/play/wwdc2025/289/)
- [Apple Developer: privacy and user preferences](https://developer.apple.com/documentation/visionos/adopting-best-practices-for-privacy)

*The cover diagram is an original conceptual illustration, not a manufacturer product photograph. The proposed applications and experiment are research ideas, not claims of validated clinical benefit.*
