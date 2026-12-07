from pathlib import Path
import json

import global_vars as gv

def save_video_dirnames_to_JSON(video_dirnames: dict):
	data_root_path = Path(gv.DATA_ROOT_DIRNAME)
	with open(data_root_path / gv.DATASETS_VIDEOS_FILENAMES_CONFIG, "w") as vfc:
		json.dump(video_dirnames, vfc, indent = 4)

def get_video_dirnames_from_JSON(video_dirnames_file: str) -> dict:
	data_root_path = Path(gv.DATA_ROOT_DIRNAME)
	with open(data_root_path / gv.DATASETS_VIDEOS_FILENAMES_CONFIG, "r") as vfc:
		video_dirnames = json.load(vfc)
	return video_dirnames

if __name__ == "__main__":
	video_dirnames = get_video_dirnames_from_JSON(gv.DATASETS_VIDEOS_FILENAMES_CONFIG)
	print(video_dirnames)