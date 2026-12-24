import math
import arcade
from settings import FIT_RATIO, MIN_ZOOM, CAMERA_LERP, ZOOM_LERP, WORLD_H, WORLD_W


class Camera:
    def __init__(self, viewport_width, viewport_height):
        self.camera = arcade.Camera2D()
        self.viewport_width = viewport_width
        self.viewport_height = viewport_height
        self.world_width = WORLD_W
        self.world_height = WORLD_H

        self.fit_ratio = FIT_RATIO
        self.min_zoom = MIN_ZOOM
        self.position_lerp = CAMERA_LERP
        self.zoom_lerp = ZOOM_LERP

        self.camera.position = (WORLD_W / 2, WORLD_H / 2)

    def update(self, targets, delta_time):

        mid_x = sum(s.center_x for s in targets) / len(targets)
        mid_y = sum(s.center_y for s in targets) / len(targets)

        cx, cy = self.camera.position
        cam_x = cx + (mid_x - cx) * self.position_lerp ** (delta_time * 60)
        cam_y = cy + (mid_y - cy) * self.position_lerp ** (delta_time * 60)

        max_dist = 0.0
        for i in range(len(targets)):
            for j in range(i + 1, len(targets)):
                d = math.hypot(
                    targets[i].center_x - targets[j].center_x,
                    targets[i].center_y - targets[j].center_y,
                )
                max_dist = max(max_dist, d)

        target_zoom = 1.0
        if max_dist > 0:
            target_zoom = min(
                self.viewport_width * self.fit_ratio / max_dist,
                self.viewport_height * self.fit_ratio / max_dist,
            )
        target_zoom = max(self.min_zoom, min(1.0, target_zoom))

        z = self.camera.zoom + (target_zoom - self.camera.zoom) * self.zoom_lerp
        self.camera.zoom = z

        half_w = (self.viewport_width / 2) / z
        half_h = (self.viewport_height / 2) / z

        if self.world_width > half_w * 2:
            cam_x = max(half_w, min(self.world_width - half_w, cam_x))
        else:
            cam_x = self.world_width / 2

        if self.world_height > half_h * 2:
            cam_y = max(half_h, min(self.world_height - half_h, cam_y))
        else:
            cam_y = self.world_height / 2

        self.camera.position = (cam_x, cam_y)

    def use(self):
        self.camera.use()
