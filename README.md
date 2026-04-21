# 🎮 StudyQuest Arena

> A gamified study progress tracker built with **Python**, **Tkinter**, and **Matplotlib** that turns learning into a fun, competitive experience.

---

## 📖 Overview

**StudyQuest Arena** is a desktop-based Python application designed to make studying more engaging through **gamification**.  
Instead of treating study tasks as routine work, this project transforms them into game-like challenges where users can:

- Earn **XP (Experience Points)**
- Increase their **level**
- Build **study streaks**
- Compete in **Study Battles**
- Track progress using a **leaderboard**
- Visualize performance through a **bar chart**

This project is ideal for students who want to stay motivated and consistent while studying.

---

## ✨ Features

### 👤 Player Management
- Add multiple players dynamically
- Prevent duplicate player entries
- Store player data in memory during runtime

### 📚 Study Task Completion
Players can complete predefined study tasks such as:
- Chapter Reading
- Assignment
- Coding Practice
- Revision
- Mock Test

Each task rewards a fixed amount of XP.

### 🏆 XP and Level System
- Every completed task adds XP to the player
- Levels are automatically calculated based on total XP
- Encourages continuous learning through progress tracking

### 🔥 Streak System
- Players build a study streak by completing tasks consistently
- If a player has a streak of **3 or more**, they earn a **+5 XP bonus**

### ⚔️ Study Battle Mode
- Two players can compete against each other
- Score is calculated based on:
  - Selected task
  - Hours studied
  - Minutes studied
- Winner receives **extra bonus XP**

### 📊 Leaderboard & Visualization
- Displays a ranked leaderboard of all players
- Shows a live **bar chart** comparing player XP
- Helps users visually track progress and competition

### 📈 Player Stats Popup
- Displays:
  - Player name
  - Total XP
  - Current level
  - Current streak

---

## 🛠️ Technologies Used

- **Python 3** – Core programming language used to build the application  
- **Tkinter** – Used for creating the graphical user interface (GUI)  
- **ttk (Tkinter Themed Widgets)** – Used for dropdown menus and styled GUI components  
- **MessageBox (Tkinter Module)** – Used for popup messages, alerts, and player statistics  
- **Matplotlib** – Used to generate the leaderboard bar chart  
- **FigureCanvasTkAgg** – Used to embed the Matplotlib chart inside the Tkinter window  

--- 

## 🎯 Problem Statement

Many students struggle with maintaining consistency and motivation while studying. Traditional study methods often feel repetitive and uninteresting, which can lead to procrastination and reduced productivity.

**StudyQuest Arena** solves this problem by introducing a **gamified learning environment** where study tasks feel like missions, progress feels rewarding, and competition adds excitement.

---

## 💡 Project Objective

The objective of this project is to:

- Make studying more interactive and enjoyable
- Encourage students to complete study tasks regularly
- Reward productivity through XP and levels
- Build consistency using a streak mechanism
- Promote healthy competition through study battles
- Provide visual feedback using a leaderboard and chart

---

## 🧠 How the System Works

The system uses a simple but effective gamification model:

1. A user adds one or more players
2. Each player can perform study-related tasks
3. Every task gives XP
4. More XP = higher level
5. Repeated task completion increases streak
6. Higher streak gives bonus XP
7. Players can battle each other for extra rewards
8. Leaderboard and graph update in real time

---

## 🕹️ Task XP Table

The following tasks are predefined in the application:

| Task | XP Reward |
|------|-----------|
| Chapter Reading | 10 XP |
| Assignment | 15 XP |
| Coding Practice | 20 XP |
| Revision | 12 XP |
| Mock Test | 25 XP |

---

## 🏅 Gamification Rules

### 1. XP Reward Rule
Each completed task gives a fixed XP reward.

### 2. Streak Bonus Rule
If a player's streak is **3 or more**, they receive:

- **+5 XP bonus** on task completion

### 3. Level Calculation Rule
Player level is calculated using the formula:

```python
level = xp // 50 + 1
i mean in this add the tech nologies
