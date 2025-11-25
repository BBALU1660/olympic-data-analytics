# Professional Olympic Analytics Dashboard Design Guide

## 1. Theme & Layout Strategy
**Goal**: Create a high-impact, executive-style dashboard that tells the story of 120 years of Olympic history.

*   **Background**: Dark Mode (Hex: `#1A1A1A`) or Deep Navy (`#0F172A`) for a premium feel.
*   **Color Palette**:
    *   **Gold**: `#FFD700`
    *   **Silver**: `#C0C0C0`
    *   **Bronze**: `#CD7F32`
    *   **Accent**: `#00A8E8` (Cyan for interactivity)
*   **Font**: Segoe UI Semibold (Standard) or DIN (if available).

---

## 2. DAX Measures (Create these first)
Go to **Modeling** tab -> **New Measure** and create these for better analysis:

```dax
// 1. Total Medals
Total Medals = SUM(MedalTally[MedalCount])

// 2. Gold Medal Count
Gold Medals = CALCULATE([Total Medals], MedalTally[Medal] = "Gold")

// 3. Participating Countries
Count Countries = DISTINCTCOUNT(MedalTally[Country])

// 4. Top Sport
Top Sport = TOPN(1, VALUES(MedalTally[Sport]), [Total Medals])
```

---

## 3. Dashboard Pages Structure

### Page 1: Executive Summary (The "Bird's Eye View")
*Target Audience: Executives / General Public*

1.  **Top KPI Cards (Row 1)**:
    *   **Total Medals Awarded** (Card Visual)
    *   **Total Athletes** (Card Visual - Distinct Count of Name)
    *   **Total Countries** (Card Visual - Measure above)
    *   **Years Covered** (Min Year - Max Year)

2.  **Global Impact (Center - Large Visual)**:
    *   **Visual**: Filled Map or Shape Map.
    *   **Field**: `Country`.
    *   **Color Saturation**: `Total Medals`.
    *   *Insight*: Instantly shows the dominance of North America and Europe.

3.  **Trend Over Time (Bottom - Line Chart)**:
    *   **Axis**: `Year`.
    *   **Values**: `Total Medals` and `Count of Athletes`.
    *   **Legend**: `Season` (Summer/Winter).
    *   *Insight*: Shows the explosion in participation post-1980.

4.  **Slicers (Left Sidebar)**:
    *   `Season` (Summer/Winter buttons).
    *   `Year` (Slider).

---

### Page 2: Country Dominance (Deep Dive)
*Target Audience: Sports Analysts*

1.  **Leaderboard (Left - Matrix Table)**:
    *   **Rows**: `Country`.
    *   **Values**: `Gold Medals`, `Silver Medals`, `Bronze Medals`, `Total Medals`.
    *   **Formatting**: Add Data Bars to the "Total Medals" column for quick visual comparison.

2.  **Medal Split (Top Right - 100% Stacked Bar)**:
    *   **Axis**: `Country` (Top 10).
    *   **Legend**: `Medal` (Gold/Silver/Bronze).
    *   *Insight*: Shows quality vs quantity (e.g., Does USA win more Golds proportionally than Russia?).

3.  **Sport Strengths (Bottom Right - Treemap)**:
    *   **Category**: `Sport`.
    *   **Values**: `Total Medals`.
    *   **Filter**: Filter this visual by the selected Country in the Leaderboard.
    *   *Interaction*: Clicking "USA" in the leaderboard should update this to show "Swimming" and "Athletics". Clicking "China" should show "Table Tennis" and "Diving".

---

### Page 3: Athlete Legends & Gender Equity
*Target Audience: Historians / Sociologists*

1.  **The G.O.A.T.s (Top Left - Bar Chart)**:
    *   **Axis**: `Name` (Top 10).
    *   **Values**: `TotalMedals` (from AthleteStats table).
    *   **Color**: Gold.
    *   *Note*: Filter out "NA" names if any.

2.  **Gender Evolution (Top Right - Area Chart)**:
    *   **Axis**: `Year`.
    *   **Values**: Count of Athletes.
    *   **Legend**: `Sex` (M/F).
    *   *Insight*: Beautifully visualizes the closing gap between male and female participation.

3.  **Physical Attributes (Bottom - Scatter Plot)**:
    *   **X-Axis**: `Weight`.
    *   **Y-Axis**: `Height`.
    *   **Legend**: `Sport`.
    *   *Insight*: Clusters show distinct body types (e.g., Gymnasts vs. Basketball players).

---

## 4. Final Polish Checklist
*   [ ] **Alignments**: Ensure all charts are perfectly aligned to a grid.
*   [ ] **Titles**: Rename "Sum of MedalCount by Country" to just "Medals by Country".
*   [ ] **Tooltips**: Add custom tooltips (e.g., hover over a year to see the Host City).
*   [ ] **Interactivity**: Turn on "Edit Interactions" to ensure Slicers affect the right charts.
