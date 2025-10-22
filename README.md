# Face-Tracking Camera System

### **Groepsleden**

*   Anish Pun
*   Bowen Liang

---


### **Omschrijving van het project**

Het doel van dit project is om een automatisch bewegende camera te bouwen die in realtime menselijke gezichten kan detecteren en volgen.
De camera zal voortdurend het beeld analyseren en door middel van beeldverwerkingstechnieken het gezicht in beeld lokaliseren.
Wanneer het gezicht zich verplaatst, stuurt het systeem twee servo’s aan om de camera automatisch te draaien en het gezicht in het midden van het beeld te houden.

---

### **Verwachte uitdaging / vereiste stappen**

1. **Hardwareopstelling**

   * Aansluiten van camera (CSI of USB) op een Jetson Nano of Raspberry Pi.
   * Aansturen van servo’s via een PCA9685 I²C-module.
   * Correcte voeding en kalibratie van servo’s.

2. **Beeldverwerking (Image Processing)**

   * Real-time videobeelden inlezen met OpenCV.
   * Kleurconversie van BGR → RGB of Grayscale.
   * Gezichtsdetectie uitvoeren via *Mediapipe* of *Haar Cascade* / CNN.
   * Lokaliseren van het middenpunt van het gezicht.
   * Berekenen van afwijking t.o.v. het beeldcentrum.

3. **Tracking & Regeltechniek**

   * Omzetten van de beeldafwijking naar servo-hoeken (pan/tilt).
   * Implementatie van een proportionele (P) of PID-regelaar voor vloeiende beweging.
   * Testen van de nauwkeurigheid en stabiliteit bij verschillende lichtomstandigheden.

4. **Integratie & Testen**

   * Continue real-time verwerking (min. 15–30 fps).
   * Verbeteren van de detectie via filtering of smoothing.
   * Eventueel uitbreiden met herkenning van specifieke personen.

---

### **Image Processing Technieken**

| Stap          | Techniek                            | Beschrijving                                                 |
| ------------- | ----------------------------------- | ------------------------------------------------------------ |
| 1             | **Beeldacquisitie**                 | Video-invoer via camera (USB/CSI)                            |
| 2             | **Pre-processing**                  | Kleurconversie, resizing, ruisonderdrukking                  |
| 3             | **Gezichtsdetectie**                | Haar Cascade, CNN of Mediapipe-model                         |
| 4             | **Lokalisatie & Tracking**          | Bepalen van gezichtsmiddelpunt en afwijking                  |
| 5             | **Visuele feedback**                | Servo-aansturing op basis van beeldcoördinaten               |

---

### **Verwachte uitdagingen**

* Realtime verwerking met voldoende snelheid (15–30 fps).
* Servo jitter minimaliseren met filtering of PID-control.
* Correcte I²C-communicatie en stroomvoorziening.

---

### **Vereiste materialen**

| Component                                  | Beschrijving                        |
| ------------------------------------------ | ----------------------------------- |
| **Jetson Nano (of Raspberry Pi 4)**        | Hoofdprocessor voor beeldverwerking |
| **CSI of USB Camera**                      | Input voor videobeelden             |
| **PCA9685 Servo Driver (I²C)**             | PWM-sturing voor servo’s            |
| **2 × SG90 of MG90S micro servo’s**        | Pan- en tilt-beweging               |
| **5 V voeding (2–4 A)**                    | Externe voeding voor servo’s        |
| **Breadboard + jumpers**                   | Verbindingen                        |

---

### **Verwacht resultaat**

Een werkend prototype van een automatische camera die menselijke gezichten realtime detecteert en volgt met vloeiende servo-bewegingen.
De camera blijft gericht op het gezicht, zelfs wanneer de persoon beweegt.
De focus van de beoordeling ligt op de **image processing pipeline**: detectie, lokalisatie, en visuele feedbackregeling.

---
