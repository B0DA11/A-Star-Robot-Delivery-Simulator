# robot.py

class Robot:

    def __init__(self, start_pos):

        self.position = start_pos

        self.collected_boxes = set()

        self.path_index = 0

        self.finished = False

    def reset(self, start_pos):

        self.position = start_pos

        self.collected_boxes.clear()

        self.path_index = 0

        self.finished = False

    def collect_box(self, box_name):

        self.collected_boxes.add(box_name)

    def has_collected(self, box_name):

        return box_name in self.collected_boxes

    def update(self, full_path):

        if self.path_index < len(full_path):

            self.position = full_path[self.path_index]

            self.path_index += 1

        else:

            self.finished = True
