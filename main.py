import matplotlib.pyplot as plt
import numpy as np


def _check_left_or_right(mirror, point):
    diff = (mirror[1][0] - mirror[0][0]) * (point[1] - mirror[0][1]) - (
        point[0] - mirror[0][0]
    ) * (mirror[1][1] - mirror[0][1])
    if diff > 0:
        return "L"
    elif diff < 0:
        return "R"
    elif diff == 0:
        return "N"


def _calculate_mirror_intersection(mirror, current_locus, next_locus):
    if _check_left_or_right(mirror, current_locus) != _check_left_or_right(
        mirror, next_locus
    ):
        print("INTERSECTION WITH MIRROR")
        return 1

    else:
        return None


def ray_caster(point, mirror, poll_rate=10, ray_num=1, ray_dist=50):
    delta = 1 / poll_rate
    angle_list = []
    angle_diff = (2 * np.pi) / ray_num
    ray = 0
    total_angle = 0
    while total_angle < (
        2 * np.pi
    ):  # Can be simplified to calculate angles of initial rays
        angle_list.append(angle_diff * ray)
        ray = ray + 1
        total_angle = total_angle + angle_diff

    initial_unit_vector_list = [
        np.array([np.cos(angle), np.sin(angle)]) for angle in angle_list
    ]

    ray_list = []
    intersect_list = []
    for unit_vector in initial_unit_vector_list:
        count = 0
        current_locus = point
        while count < ray_dist:
            next_locus = current_locus + (unit_vector * delta)
            if _calculate_mirror_intersection(mirror, current_locus, next_locus) == 1:
                intersect_list.append(current_locus)
            ray_list.append(next_locus)
            count = count + 1
            current_locus = next_locus
    return ray_list, intersect_list


if __name__ == "__main__":
    # Point object
    import argparse

    parser = argparse.ArgumentParser(
        description="A ray caster setup for learning Ray Optics"
    )
    parser.add_argument(
        "--setup",
        "-s",
        action="store_true",
        help="User can plot only the setup with no rays",
    )
    args = parser.parse_args()

    s1 = np.array([1, 5])

    # Mirror Location

    m1 = [np.array([3, 3]), np.array([3, 6])]
    rays, intersects = ray_caster(s1, m1, poll_rate=10, ray_num=20, ray_dist=50)

    fig, ax = plt.subplots()  # Create a figure containing a single Axes.
    ax.plot([points[0] for points in m1], [points[1] for points in m1], color="black")
    if not args.setup:
        ax.scatter(
            [points[0] for points in rays],
            [points[1] for points in rays],
            color="red",
            alpha=0.2,
        )
        ax.scatter(
            [points[0] for points in intersects],
            [points[1] for points in intersects],
            color="blue",
            alpha=1,
        )

    ax.scatter([s1[0]], [s1[1]], color="green")
    plt.show()  # Show the figure.
