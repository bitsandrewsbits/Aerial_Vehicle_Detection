# class for generating data.yaml file for YOLO Detection dataset
from pathlib import Path

import global_vars as gv

class YOLO_Detection_Dataset_Config_Generator:
	def __init__(self):
		self.dataset_root_path = Path(gv.DATASET_ROOT_DIRNAME)

	def main(self):
		print("[INFO] Generating data.yaml as YOLO dataset config...")
		dataset_config_filename = "data.yaml"
		dataset_config_lines = [
			f"path: {self.dataset_root_path}",
			f"train: {gv.DATASET_IMAGES_DIRNAME}/train",
			f"test: {gv.DATASET_IMAGES_DIRNAME}/test",
			f"names:",
			f"\t{gv.TARGET_VEHICLE_CLASS_ID}: {gv.TARGET_VEHICLE_CLASS}"
		]
		with open(self.dataset_root_path / dataset_config_filename, "wt") as dcf:
			for config_line in dataset_config_lines:
				dcf.write(config_line + '\n')

if __name__ == "__main__":
	dataset_config_generator = YOLO_Detection_Dataset_Config_Generator()
	dataset_config_generator.main()