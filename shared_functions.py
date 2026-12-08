from pathlib import Path
import json

import global_vars as gv

def save_video_filenames_to_JSON(video_filenames: dict):
	data_root_path = Path(gv.DATA_ROOT_DIRNAME)
	with open(data_root_path / gv.DATASETS_VIDEOS_FILENAMES_CONFIG, "w") as vfc:
		json.dump(video_filenames, vfc, indent = 4)

def get_video_filenames_from_JSON() -> dict:
	data_root_path = Path(gv.DATA_ROOT_DIRNAME)
	with open(data_root_path / gv.DATASETS_VIDEOS_FILENAMES_CONFIG, "r") as vfc:
		video_filenames = json.load(vfc)
	return video_filenames

if __name__ == "__main__":
	video_filenames = get_video_filenames_from_JSON()
	print(video_filenames)