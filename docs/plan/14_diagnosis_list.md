# Diagnosis list: draft for Peter to correct

Used on the admission form (step 1.4) and in reports (step 4.1). Bone codes were checked against the [AO/OTA 2018 booklet](https://online.ao-alliance.org/images/PDF/AO_OTA_Classification/AOOTA_Classification_2018_Info_Booklet_T12_18011901.pdf). The diagnosis names are common orthopaedic terms. I could not open the Orthobullets topic index, so the list has **not** been compared with it. Its text will not be copied, because it is copyrighted.

Every field is optional. Every list ends with "Other", which needs text.

## Fractures

| Region | Bone and part | AO/OTA | Common names offered | Report group (proposed) |
| --- | --- | --- | --- | --- |
| Shoulder | Clavicle | 15 | Medial, shaft, lateral | Other |
| | Scapula | 14 | Body, neck, glenoid | Other |
| Arm | Humerus, proximal | 11 | Surgical neck, tuberosity, head | Major long bones |
| | Humerus, shaft | 12 | Shaft | Major long bones |
| | Humerus, distal | 13 | Supracondylar, lateral condyle, medial epicondyle, intercondylar | Supracondylar if 12 or younger and supracondylar, otherwise major long bones |
| Forearm | Radius, proximal, shaft, distal | 2R1, 2R2, 2R3 | Radial head or neck, shaft, Galeazzi, distal radius | Minor long bones |
| | Ulna, proximal, shaft, distal | 2U1, 2U2, 2U3 | Olecranon, coronoid, shaft, Monteggia, styloid | Minor long bones |
| Hand | Carpals, metacarpals, phalanges | 71 to 78 | Scaphoid, metacarpal neck, phalanx | Other |
| Pelvis | Pelvic ring | 61 | Stable, partly stable, unstable | Other |
| | Acetabulum | 62 | Wall, column, both columns | Other |
| Thigh | Femur, proximal | 31 | Trochanteric, subtrochanteric*, femoral neck, femoral head | Major long bones |
| | Femur, shaft | 32 | Shaft | Major long bones |
| | Femur, distal | 33 | Supracondylar, condylar, intercondylar | Major long bones |
| Knee | Patella | 34 | Transverse, comminuted, pole | Other |
| Leg | Tibia, proximal | 41 | Tibial plateau, tibial tubercle | Major long bones |
| | Tibia, shaft | 42 | Shaft, with or without fibula | Major long bones |
| | Tibia, distal | 43 | Pilon | Major long bones |
| | Fibula | 4F1, 4F2, 4F3 | Proximal, shaft, distal | Minor long bones |
| Ankle | Malleoli | 44 | Lateral, medial, bimalleolar, trimalleolar | Ankles |
| Foot | Talus, calcaneus, midfoot, metatarsals, phalanges | 81 to 88 | Talar neck, calcaneus, Lisfranc, metatarsal | Other |
| Spine | Cervical, thoracic, lumbar, sacral | 5 | Compression, burst, fracture-dislocation | Other |

*Subtrochanteric fractures are usually coded as shaft (32). The app will suggest the code and let the doctor change it.

## Extra fracture details

| Detail | Choices |
| --- | --- |
| Side | Left, right, both, not applicable |
| Position | Proximal, mid-shaft, distal |
| Joint | Extra-articular, partly intra-articular, completely intra-articular |
| Shaft pattern | Simple (A), wedge (B), multifragmentary (C) |
| Skin | Closed, open |
| Gustilo-Anderson, if open | I, II, IIIA, IIIB, IIIC, not yet graded |
| Growth plate, if 12 or younger | Salter-Harris I, II, III, IV, V |
| AO/OTA code | Suggested from the choices above, or typed |

For most bone ends, AO/OTA type A is outside the joint, B is partly in the joint and C is completely in the joint. The upper humerus, upper femur and malleoli follow different rules, so the app will not suggest a letter for those.

## Soft tissue and other conditions

| Group | Choices |
| --- | --- |
| Dislocation | Shoulder, elbow, wrist, hip, knee, ankle, fingers or toes |
| Tendon and ligament | Achilles, quadriceps or patellar tendon, hand flexor, hand extensor, knee ligament |
| Wound | Laceration, crush, degloving, gunshot, stab, bite, burn |
| Limb at risk | Compartment syndrome, blood vessel injury, nerve injury, traumatic amputation |
| Infection | Abscess, septic arthritis, osteomyelitis, necrotising infection, hand infection, infected implant |
| After earlier treatment | Non-union, malunion, failed implant, implant removal |
| Other conditions | Diabetic foot, tumour or pathological fracture, clubfoot, slipped upper femoral epiphysis, Perthes, arthritis, degenerative spine |

## Settled by the screen specification

1. Distal humerus fractures from age 13 count as major long bones. At 12 or younger they count as supracondylar, and a doctor can change this.
2. Ankles means malleolar fractures only. Pilon fractures count as major long bones.
3. Clavicle, hand, foot, pelvis and spine count as Other.
