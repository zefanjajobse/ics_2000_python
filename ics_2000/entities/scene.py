from typing import TYPE_CHECKING

from ics_2000.entities.entity import Entity

from ..model.device_data import DeviceData

if TYPE_CHECKING:
    from ..hub import Hub


class Scene(Entity):
    def __init__(self, hub: "Hub", device_data: DeviceData):
        super().__init__(hub, device_data, "scene")

    def run(self, send_local: bool):
        self._hub.run_scene(self.entity_id, send_local)
