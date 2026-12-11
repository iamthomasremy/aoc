class Day02:
    def __init__(self, raw_input: str):
        self.raw_input = raw_input
        self.parsed_input = None

    def parse_input(self):
        self.parsed_input = []
        for c in self.raw_input.strip():
            self.parsed_input.append(c)

    def part1(self) -> int:
        waypoints = "roygbv"
        distance = 0
        last_step = "r"
        for step in self.parsed_input:
            lstepi = waypoints.index(last_step)
            cstepi = waypoints.index(step)
            if lstepi == cstepi:
                distance += len(waypoints)
            elif lstepi < cstepi:
                distance += cstepi - lstepi
            else:
                distance += len(waypoints) - (lstepi - cstepi)
            last_step = step
        return distance

    def part2(self):
        waypoints = "roygbv"
        waypoints_count = {"r": 0, "o": 0, "y": 0, "g": 0, "b": 0, "v": 0}
        for step in self.parsed_input:
            waypoints_count[step] += 1

        distance = 0
        last_step = "r"
        for _ in range(len(self.parsed_input)):
            reachable_waypoints = []
            for w, c in waypoints_count.items():
                if c > 0:
                    reachable_waypoints.append(w)

            b_next_waypoint = ""
            b_next_waypoint_distance = 0
            for w in reachable_waypoints:
                lstepi = waypoints.index(last_step)
                wstepi = waypoints.index(w)
                d = 0
                if lstepi == wstepi:
                    d = len(waypoints)
                elif lstepi < wstepi:
                    d = wstepi - lstepi
                else:
                    d = len(waypoints) - (lstepi - wstepi)
                if d > b_next_waypoint_distance:
                    b_next_waypoint_distance = d
                    b_next_waypoint = w

            distance += b_next_waypoint_distance
            last_step = b_next_waypoint
            waypoints_count[last_step] -= 1

        return distance