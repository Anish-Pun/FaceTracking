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

   * Aansluiten van camera (CSI of USB) op een Raspberry Pi.
   * Correcte voeding en kalibratie van servo’s.

2. **Beeldverwerking (Image Processing)**

   * Real-time videobeelden inlezen met OpenCV.
   * Kleurconversie van BGR → RGB of Grayscale.
   * Gezichtsdetectie .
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
| 3             | **Gezichtsdetectie**                | Detect Face on the screen.                        |
| 4             | **Lokalisatie & Tracking**          | Bepalen van gezichtsmiddelpunt en afwijking                  |
| 5             | **Visuele feedback**                | Servo-aansturing op basis van beeldcoördinaten               |

---

### **Verwachte uitdagingen**

* Realtime verwerking met voldoende snelheid (15–30 fps).
* Servo jitter minimaliseren met filtering of PID-control.
---

### **Vereiste materialen**

| Component                                  | Beschrijving                        |
| ------------------------------------------ | ----------------------------------- |
| **Raspberry pi 4**        | Hoofdprocessor voor beeldverwerking |
| **CSI of USB Camera**                      | Input voor videobeelden             |         |
| **2× Servo’s**        | Pan- en tilt-beweging               |
| **5 V voeding**                    | Externe voeding voor servo’s        |
| **Breadboard + jumpers**                   | Verbindingen                        |

---

### **Verwacht resultaat**

Een werkend prototype van een automatische camera die menselijke gezichten realtime detecteert en volgt met vloeiende servo-bewegingen.
De camera blijft gericht op het gezicht, zelfs wanneer de persoon beweegt.
De focus van de beoordeling ligt op de **image processing pipeline**: detectie, lokalisatie, en visuele feedbackregeling.

---
