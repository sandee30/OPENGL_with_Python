# 🎨 Rotating 3D Colored Cube using PyOpenGL & Pygame

A simple 3D rotating colored cube built using **Python**, **Pygame**, and **PyOpenGL**.

This project demonstrates fundamental 3D graphics concepts including:

- 3D vertex definition
- Perspective projection
- Depth buffering
- Surface rendering using `GL_QUADS`
- Wireframe edge rendering
- Real-time rotation
- Basic color handling in OpenGL

---

## 🚀 Preview


<img width="1024" height="800" alt="image" src="https://github.com/user-attachments/assets/a9e8ef99-2b35-49cb-928b-307a47f6e635" />



Install required libraries:

```bash
pip install pygame-ce PyOpenGL PyOpenGL_accelerate
```

---

## ▶️ Run the Program

```bash
python main.py
```

A window will open displaying a rotating colored 3D cube.

---

## 📚 Concepts Practiced

### 🔹 1. Vertices
Each corner of the cube is defined in 3D space:
```
(x, y, z)
```

---

### 🔹 2. Surfaces
Each face of the cube is defined using 4 vertices (QUADS).

---

### 🔹 3. Edges
Lines are drawn using `GL_LINES` to create the cube wireframe.

---

### 🔹 4. Perspective Projection
Using:

```python
gluPerspective(45, aspect_ratio, 0.1, 50.0)
```

This simulates a real 3D camera.

---

### 🔹 5. Transformations
- `glTranslatef()` moves the cube away from the camera
- `glRotatef()` rotates the cube every frame

---

### 🔹 6. Depth Buffer
Using:

```python
GL_DEPTH_BUFFER_BIT
```

Ensures proper 3D rendering order.

---

## 🎯 Learning Purpose

This project is part of my journey into:

- Computer Graphics
- OpenGL fundamentals
- 3D mathematics
- Graphics pipeline understanding
- Game development basics





