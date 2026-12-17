# pipeline of YOLO Detecion dataset archive creation
import shutil
from pathlib import Path
import os

import videos_frames_preparation as vfp
import dataset_video_frames_annotator as dvfa
import YOLO_Detection_dataset_config_generator as yddcg
import global_vars as gv

def main():
	video_decompositor = vfp.Dataset_Videos_Frames_Decompositor()
	video_decompositor.main()

	vf_annotator = dvfa.Dataset_Videos_Frames_YOLO_Annotator()
	vf_annotator.main()
	
	dataset_config_generator = yddcg.YOLO_Detection_Dataset_Config_Generator()
	dataset_config_generator.main()
	
	archived_datasets_path = Path(gv.ARCHIVED_DATASETS_ROOT_DIRNAME)
	archived_datasets_path.mkdir(parents = True, exist_ok = True)
	dataset_archive_path = archived_datasets_path / gv.ARCHIVED_DATASET_FILENAME
	
	if f"{gv.ARCHIVED_DATASET_FILENAME}.zip" in os.listdir(archived_datasets_path):
		print(f"[WARN] {gv.ARCHIVED_DATASET_FILENAME}.zip already existed!")
	else:
		print(f"[INFO] Making a dataset archive and save in {dataset_archive_path}...")
		shutil.make_archive(
			base_name = dataset_archive_path,
			format = "zip",
			root_dir = gv.DATASET_ROOT_DIRNAME
		)

if __name__ == "__main__":
	main()
