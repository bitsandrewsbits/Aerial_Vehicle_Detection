# frame vechicle objects annotator via YOLO model
import ultralytics as ul
import torch
import numpy as np
from pathlib import Path
import requests
import os

import global_vars as gv
import shared_functions as sh

class Dataset_Videos_Frames_YOLO_Annotator:
    def __init__(self):
        self.compute_device = "cuda" if torch.cuda.is_available() else "cpu"
        self.dataset_root_path = Path(gv.DATASET_ROOT_DIRNAME)
        self.dataset_images_path = self.dataset_root_path / gv.DATASET_IMAGES_DIRNAME
        self.dataset_types = os.listdir(self.dataset_images_path)
        self.models_dir_path = Path(gv.MODELS_DIRNAME)
        self.detection_model = object
        self.coco_vehicle_classIDs_to_target_classID = {}

    def main(self):
        self.download_detection_model()
        self.load_model_from_disk()
        self.model_classIDs_to_classes = self.get_model_classIDs_to_classes()
        self.map_coco_vehicle_classIDs_to_target_vehicle_classID()

        for dataset_type in self.dataset_types:
            self.dataset_images_labeling(dataset_type)

    def download_detection_model(self):
        self.models_dir_path.mkdir(parents = True, exist_ok = True)
        self.detection_model_path = self.models_dir_path / gv.VEHICLE_DETECTION_MODEL_NAME
        YOLO_model_url = f"https://github.com/ultralytics/assets/releases/download/v8.4.0/{gv.VEHICLE_DETECTION_MODEL_NAME}"
        if not self.detection_model_path.exists():
            print(f"[INFO] Downloading YOLO model to {self.detection_model_path}...")
            response = requests.get(YOLO_model_url)
            response.raise_for_status()
            model = response.content
            with open(self.detection_model_path, "wb") as m_f:
                m_f.write(model)
        else:
            print("[WARN] Model was already downloaded!")

    def load_model_from_disk(self):
        self.detection_model = ul.YOLO(self.detection_model_path)

    def dataset_images_labeling(self, dataset_type: str):
        dataset_images_labels_path = self.dataset_root_path / gv.DATASET_LABELS_DIRNAME / dataset_type
        dataset_images_labels_path.mkdir(parents = True, exist_ok = True)

        if os.listdir(dataset_images_labels_path) != []:
            print(f"[WARN] Labels dir with annotations for {dataset_type}-dataset already existed!")
        else:
            print(f"[INFO] Creating labels dir from {dataset_type}-dataset images...")
            dataset_type_images_path = self.dataset_images_path / dataset_type
            image_names = os.listdir(dataset_type_images_path)
            for image_name in image_names:
                image_path = dataset_type_images_path / image_name
                model_inference = self.get_model_inference(image_path)
                detect_objs_classes_bounding_boxes = self.get_detect_objs_classes_bounding_boxes(
                    model_inference.boxes
                )
                image_annotation_filename = self.get_annotation_filename(image_name)
                image_annotation_path = dataset_images_labels_path / image_annotation_filename
                self.write_image_vehicle_annotation(image_annotation_path, detect_objs_classes_bounding_boxes)

    def get_model_inference(self, image_path: Path):
        model_inference_result = self.detection_model(image_path)
        return model_inference_result[0]

    def get_detect_objs_classes_bounding_boxes(self, inference_bboxes):
        detect_objs_classes_bounding_boxes = {
            "classes": inference_bboxes.cls.tolist(),
            "bboxes": inference_bboxes.xyxyn.tolist()
        }
        return detect_objs_classes_bounding_boxes

    def get_annotation_filename(self, image_filename: str):
        image_filename_without_ext = image_filename.split('.')[0]
        image_annotation_filename = f"{image_filename_without_ext}.txt"
        return image_annotation_filename

    def write_image_vehicle_annotation(self, img_annotation_path: Path, img_annotation: dict):
        bboxes_classes = img_annotation["classes"]
        bboxes_coordinates = img_annotation["bboxes"]
        with open(img_annotation_path, "wt") as iaf:
            for bbox_class, image_bbox in zip(bboxes_classes, bboxes_coordinates):
                bbox_class_annotation_elem = [str(int(bbox_class))]
                if bbox_class_annotation_elem[0] in self.coco_vehicle_classIDs_to_target_classID.keys():
                    target_bbox_class_annotation_elem = [
                        self.coco_vehicle_classIDs_to_target_classID[bbox_class_annotation_elem[0]]
                    ]
                    bboxes_coordinates_rounded_str = [str(round(bbox_crdinat, 4)) for bbox_crdinat in image_bbox]
                    all_annotation_elems = target_bbox_class_annotation_elem + bboxes_coordinates_rounded_str
                    one_bbox_annotation_str = " ".join(all_annotation_elems) + '\n'
                    iaf.write(one_bbox_annotation_str)

    def get_model_classIDs_to_classes(self) -> dict:
        model_detection_classes = self.detection_model.names
        return model_detection_classes

    def map_coco_vehicle_classIDs_to_target_vehicle_classID(self):
        for coco_classID, coco_class in self.model_classIDs_to_classes.items():
            if coco_class in gv.COCO_VEHICLE_CLASSES:
                self.coco_vehicle_classIDs_to_target_classID[str(coco_classID)] = gv.TARGET_VEHICLE_CLASS_ID

if __name__ == "__main__":
    vf_annotator = Dataset_Videos_Frames_YOLO_Annotator()
    vf_annotator.main()