# Detailed Power BI Build Guide: Olympic Analytics

This guide provides click-by-click instructions to build the Professional Olympic Dashboard.

---

## Phase 1: Global Setup (Do this first)

### 1. Set the Dark Theme
1.  Open Power BI Desktop.
2.  Go to the **View** tab (top menu).
3.  Click the arrow in the **Themes** gallery.
4.  Select **Customize current theme**.
5.  **Name and Colors**:
    *   Color 1: `#FFD700` (Gold)
    *   Color 2: `#C0C0C0` (Silver)
    *   Color 3: `#CD7F32` (Bronze)
    *   Color 4: `#00A8E8` (Cyan/Blue)
6.  **Page**:
    *   Wallpaper -> Color: `#1A1A1A` (Dark Grey).
    *   Transparency: 0%.
7.  Click **Apply**.

### 2. Create DAX Measures
1.  Go to the **Modeling** tab -> Click **New Measure**.
2.  Paste the following code (one by one):
    *   `Total Medals = SUM(MedalTally[MedalCount])`
    *   `Gold Medals = CALCULATE([Total Medals], MedalTally[Medal] = "Gold")`
    *   `Silver Medals = CALCULATE([Total Medals], MedalTally[Medal] = "Silver")`
    *   `Bronze Medals = CALCULATE([Total Medals], MedalTally[Medal] = "Bronze")`
    *   `Count Countries = DISTINCTCOUNT(MedalTally[Country])`

---

## Phase 2: Building Page 1 - "Executive Summary"

**Goal**: A high-level overview of the entire history.

### Step 1: The Slicer Sidebar (Left)
1.  Click the **Slicer** icon (looks like a funnel).
2.  Drag `MedalTally[Season]` to **Field**.
3.  **Format Visual** (Paintbrush icon) -> **Slicer settings** -> **Orientation**: Horizontal (Buttons).
4.  Move it to the top-left corner.
5.  Create another Slicer for `MedalTally[Year]`. Set it to **Between** (Slider). Place it below the Season slicer.

### Step 2: KPI Cards (Top Row)
1.  Click the **Card** visual (looks like '123').
2.  Drag `Total Medals` measure to **Fields**.
3.  **Format**:
    *   **Callout value**: Color White, Size 30.
    *   **Label**: Turn off "Category label". Add a Title "Total Medals".
    *   **Background**: Turn off (make it transparent).
4.  Copy-Paste this card 2 times.
    *   Change Field to `Count Countries`. Title: "Participating Nations".
    *   Change Field to `AthleteStats[Name]` (Right click -> Count Distinct). Title: "Total Athletes".

### Step 3: The Global Map (Center)
1.  Click **Filled Map** (or Shape Map).
2.  **Location**: Drag `MedalTally[Country]`.
3.  **Tooltips**: Drag `Total Medals`, `Gold Medals`.
4.  **Format** -> **Map settings** -> **Style**: Dark.
5.  **Fill colors**: Click **fx** (Conditional Formatting).
    *   Gradient based on `Total Medals`.
    *   Min: Dark Blue, Max: Gold.

### Step 4: Time Trend (Bottom)
1.  Click **Line Chart**.
2.  **X-Axis**: Drag `MedalTally[Year]`.
3.  **Y-Axis**: Drag `Total Medals`.
4.  **Legend**: Drag `MedalTally[Season]`.
5.  **Format**:
    *   **Lines**: Turn on "Stepped" for a cool look, or leave smooth.
    *   **Data Labels**: Turn On.

---

## Phase 3: Building Page 2 - "Country Dominance"

**Goal**: Compare countries against each other.

### Step 1: The Leaderboard (Left)
1.  Click **Matrix** visual.
2.  **Rows**: Drag `MedalTally[Country]`.
3.  **Values**: Drag `Gold Medals`, `Silver Medals`, `Bronze Medals`, `Total Medals`.
4.  **Sort**: Click the header of "Total Medals" to sort descending.
5.  **Format** -> **Cell elements**:
    *   Turn on **Data bars** for "Total Medals". Set Positive bar color to Gold.

### Step 2: Medal Split (Top Right)
1.  Click **100% Stacked Bar Chart**.
2.  **Y-Axis**: Drag `MedalTally[Country]`.
3.  **X-Axis**: Drag `Total Medals`.
4.  **Legend**: Drag `MedalTally[Medal]`.
5.  **Filters panel** (on the right):
    *   Drag `Country` to "Filters on this visual".
    *   Filter Type: **Top N**.
    *   Show top: 10.
    *   By value: `Total Medals`.
    *   Click **Apply filter**.

### Step 3: Sport Strengths (Bottom Right)
1.  Click **Treemap**.
2.  **Category**: Drag `MedalTally[Sport]`.
3.  **Values**: Drag `Total Medals`.
4.  **Format**:
    *   **Colors**: Set to a single color (e.g., Cyan).
5.  **Test it**: Click "United States" in your Matrix table (Step 1). Watch the Treemap update to show "Swimming" and "Athletics" as the biggest boxes.

---

## Phase 4: Building Page 3 - "Athlete Legends"

**Goal**: Individual performance analysis.

### Step 1: Top Athletes (Left)
1.  Click **Clustered Bar Chart**.
2.  **Y-Axis**: Drag `AthleteStats[Name]`.
3.  **X-Axis**: Drag `AthleteStats[TotalMedals]`.
4.  **Filters panel**:
    *   Filter `Name` -> Top N -> Top 15 -> By `TotalMedals`.
    *   Filter `Name` -> Advanced filtering -> "does not contain" -> "NA".

### Step 2: Gender Evolution (Right)
1.  Click **Area Chart**.
2.  **X-Axis**: Drag `GenderStats[Year]`.
3.  **Y-Axis**: Drag `GenderStats[UniqueAthletes]`.
4.  **Legend**: Drag `GenderStats[Sex]`.
5.  **Format**:
    *   Change colors: Male (Blue), Female (Pink/Purple).
    *   This chart will clearly show the rise of female athletes over time.

---

## Final Touches
1.  **Titles**: Double-click every chart title and rename it to something simple (e.g., "Medals by Year").
2.  **Align**: Use the **Format** -> **Align** tool to make sure charts are perfectly lined up.
3.  **Save**: Save your file as `Olympic_Analytics_Dashboard.pbix`.
