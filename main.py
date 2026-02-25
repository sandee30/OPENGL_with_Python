import pygame as pg
from OpenGL import *
from OpenGL.GL import *
from OpenGL.GLU import *

vertices = (
    (1, -1, -1),
    (1, 1, -1),
    (-1, 1, -1),
    (-1, -1, -1),
    (1, -1, 1),
    (1, 1, 1),
    (-1, -1, 1),
    (-1, 1, 1)
)

edges = (
    (0,1),
    (0,3),
    (0,4),
    (2,1),
    (2,3),
    (2,7),
    (6,3),
    (6,4),
    (6,7),
    (5,1),
    (5,4),
    (5,7)

)

surfaces = (
    (0,1,2,3),
    (3,2,7,6),
    (6,7,5,4),
    (4,5,1,0),
    (1,5,7,2),
    (4,0,3,6)
)

colors = (
    (0,0,0),
    (0,0,1),
    (0,1,0),
    (0,1,1),
    (1,0,0),
    (1,0,1),
    (1,1,0),    
    (1,1,1)
)



def Cube():

    glBegin(GL_QUADS)
    x=0
    for surface in surfaces:
        x+=1
        for vertex in surface: 
            glColor3fv(colors[x])
            glVertex3fv(vertices[vertex])
    glEnd()


    glBegin(GL_LINES)
    for edge in edges: 
        for vertex in edge:
            glVertex3fv(vertices[vertex])

    glEnd()

def main():
    pg.init()
    display = (800,600)
    pg.display.set_mode(display, pg.DOUBLEBUF|pg.OPENGL)

    gluPerspective(45, display[0]/display[1], 0.1, 50.0)

    glTranslatef(0.0, 0.0, -5)

    glRotatef(2,0,0,0)

    while True: 
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()
        glRotatef(2,1,3,1)
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        Cube()
        pg.display.flip()
        pg.time.wait(10)

main()
