import streamlit.components.v1 as components
from pathlib import Path

frontend_path = Path(__file__).parent / "frontend"

_camera_component = components.declare_component(
    "lens_custom_camera",
    path=str(frontend_path)
)


def custom_camera(
    key="lens_camera",
    motion_threshold=0.02,
    stability_duration=400
):
    return _camera_component(
        key=key,
        motion_threshold=motion_threshold,
        stability_duration=stability_duration,
        default=None
    )