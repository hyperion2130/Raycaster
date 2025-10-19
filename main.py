import matplotlib.pyplot as plt
import numpy as np


def ray_caster(point, mirror, poll_rate=10, ray_num=1, ray_dist=50) :
    delta = 1/poll_rate
    count = 1
    angle_list = []
    angle_diff = (2*np.pi)/ray_num
    ray = 0
    total_angle = 0
    while(total_angle < (2*np.pi)):
        angle_list.append(angle_diff*ray)
        ray = ray + 1
        total_angle = total_angle + angle_diff

    unit_vector_list = [np.array([np.cos(angle), np.sin(angle)]) for angle in angle_list]
    unit_vectors = np.array([1,0]) # Calcualte unit vectors as per number of rays
    ray_list = []
    while count < ray_dist :
        for unit_vector in unit_vector_list:
            ray_list.append(point + (unit_vector*delta*count))
        count = count + 1
    return ray_list

if __name__ == '__main__' :
# Point object

    s1 = np.array([5,5])

    # Mirror Location

    m1 = [np.array([3,3]), np.array([3, 6])]
    rays = ray_caster(s1,m1,ray_num=10)

    fig, ax = plt.subplots()             # Create a figure containing a single Axes.
    ax.scatter([s1[0]],[s1[1] ] )  # Plot some data on the Axes.
    ax.plot(
        [points[0] for points in m1],
        [points[1] for points in m1], color = 'black'
    )
    ax.scatter(
        [points[0] for points in rays],
        [points[1] for points in rays], color = 'red', alpha= 0.2
    )
    plt.show()                           # Show the figure.
