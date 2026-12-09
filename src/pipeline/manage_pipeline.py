"""
Institution: Embrapa Rice and beans 
Project: AgriVisionDetector
Description: Implements the management of the AgriVision detector pipeline.
Authors: 
    Dr. Rubens de Castro Pereira - Research and Development at Embrapa Rice and Beans 
    Dr. Ricardo da Silva Torres - AIN at Wageningen University & Research
    Dr. Murillo Lobo Jr. - Research and Development at Embrapa Rice and Beans 
Date: 20/11/2026 
Version: 1.0
Command line:
- python .{contra-barra}my-python-modules{contra-barra}manage_pipeline.py --os windows --parameter manage_pipeline_parameters_linux_tropispore_dataset.json

"""

# Basic python and ML Libraries
import os
# from datetime import datetime
# import copy
import json 
import argparse
import sys
from pathlib import Path

# Adding the project root folder to the sys.path to import modules from core and model_diversity
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

# Importing python modules
from core.manage_log import *
from core.tasks import Tasks
# from model_diversity.compute_model_clustering import * 
# from model_diversity.perform_bounding_boxes_fusion import * 


# ###########################################
# Application Methods
# ###########################################

# ###########################################
# Methods of Level 1
# ###########################################

def main():
    """
    Main method to manage the AgriVision detector pipeline
    """

    print(f'')
    print(f'###########################################')
    print(f'Starting AgriVision detector pipeline...')
    print(f'###########################################')
    print(f'')    

    parser = argparse.ArgumentParser(description="Example script with arguments")
    parser.add_argument("--os", type=str, help="Operational System")
    parser.add_argument("--parameter", type=str, help="Parameter File")
    args = parser.parse_args()
    print("Operational System:", args.os)
    if args.os not in ['windows', 'linux']:
        print(f'')
        print(f'Attention: missing parameters in the command line: "linux" or "windows"')
        print(f'')
        exit()
    if args.parameter is None:
        print(f'')
        print(f'Attention: missing parameters in the command line: "parameter"')
        print(f'')
        exit()
        
    # creating Tasks object 
    processing_tasks = Tasks()

    # setting dictionary initial parameters for processing
    if args.os == "windows":
        # full_path_project = 'E:\Doctorate\White-Mold-Applications\wm-model-diversity'
        full_path_project = ''
    else:
        full_path_project = '/home/m353611/project/agri-vision-detector/src'

    print(f'full_path_project : {full_path_project}')


    # getting application parameters 
    processing_tasks.start_task('Getting application parameters')
    parameters_filename = args.parameter
    path_pipeline_parameters = os.path.join(full_path_project, 'pipeline')
    parameters = get_parameters(path_pipeline_parameters, parameters_filename)
    processing_tasks.finish_task('Getting application parameters')

    print(f'parameters:')
    print(json.dumps(parameters, indent=4, ensure_ascii=False))
    exit()

    # arranging paths and folders according to os running
    arrange_paths_and_folders_according_to_os_running(parameters, args.os)


    # getting distance functions list to process
    args_parameter = args.parameter
    args_os = args.os
    distance_functions_to_process = parameters['input']['distance_function'].items()

    # processing hierarchical clustering for one diversity measure
    for _, distance_function_value in distance_functions_to_process:        
        if distance_function_value[2]:
            distance_function_to_process = distance_function_value
            print(f'Processing hierarchical clustering for distance function: {distance_function_value}')
            process_hierarchical_clustering_for_one_diversity_measure(
                    full_path_project, args_parameter, args_os, distance_function_to_process)
            
    
# def process_hierarchical_clustering_for_one_diversity_measure(full_path_project, 
#                                                               args_parameter, args_os, 
#                                                               distance_function_to_process):

#     # creating Tasks object 
#     processing_tasks = Tasks()

#     # getting application parameters 
#     processing_tasks.start_task('Getting application parameters')
#     parameters_filename = args_parameter
#     parameters = get_parameters(full_path_project, parameters_filename)
#     processing_tasks.finish_task('Getting application parameters')

#     # arranging paths and folders according to os running
#     arrange_paths_and_folders_according_to_os_running(parameters, args_os)

#     # getting last running id
#     processing_tasks.start_task('Getting running id')
#     running_id = get_running_id(parameters)
#     processing_tasks.finish_task('Getting running id')

#     # setting output folder results
#     processing_tasks.start_task('Setting result folders')
#     diversity_experiment = 'clt'
#     set_result_folders(parameters, diversity_experiment, distance_function_to_process[0])
#     processing_tasks.finish_task('Setting result folders')
    
#     # creating log file 
#     processing_tasks.start_task('Creating log file')
#     logging_create_log(
#         parameters['results']['log_folder'], 
#         parameters['results']['log_filename']
#     )
#     processing_tasks.finish_task('Creating log file')

#     logging_info('White Mold Research')
#     logging_info('Compute Model Clustering based on Diversity Measure' + LINE_FEED)

#     logging_info(f'')
#     logging_info(f'>> Set input image folders')
#     logging_info(f'')
#     logging_info(f'>> Get running id')
#     logging_info(f'running id: {str(running_id)}')   
#     logging_info(f'')
#     logging_info(f'>> Set result folders') 
  
#     # creating new instance of parameters file related to current running
#     processing_tasks.start_task('Saving processing parameters')
#     save_processing_parameters(parameters_filename, parameters)
#     processing_tasks.finish_task('Saving processing parameters')
   
#     original_parameters = copy.deepcopy(parameters)    

#     # computing the model clustering based on diversity measure
#     processing_tasks.start_task('Computing Model Clustering based on Diversity Measure')
#     models_selection_methods, dataset_model_performance_metrics_dic = \
#         process_model_clustering(parameters, distance_function_to_process)
#     processing_tasks.finish_task('Computing Model Clustering based on Diversity Measure')

#     # Setting all detectors as selected models for fusion
#     # 26/09/2026 - This test aims to fuse all detectors of the dataset.
#     # models_selection_methods = prepare_fusion_for_all_detectors(parameters, models_selection_methods)
#     # print(f'')
#     # print(f'models_selection_methods: {models_selection_methods}')
#     # print(f'selected_models for fusion: {models_selection_methods["sm01-higher-avrgiou-f1"]["models_selection_method"].selected_models}')


#     print(f'')
#     print(f'dataset_model_performance_metrics_dic: {dataset_model_performance_metrics_dic}')
#     print(f'')
#     # dataset_model_performance_metrics_dic["valid"]["swm-dataset-model_ssd"].info()
#     # dataset_model_performance_metrics_dic["test"]["swm-dataset-model_ssd"].info()

#     # removing valid data from dicionary to save memory 
#     dataset_model_performance_metrics_dic["valid"] = {}
#     print(f'dataset_model_performance_metrics_dic["valid"] removed: {dataset_model_performance_metrics_dic["valid"]}')

#     # performing bounding boxes fusion
#     if parameters['input']['processing_rules']['run_detector_fusion']:
#         processing_tasks.start_task('Performing bounding boxes fusion methods')
#         input_dataset_type = 'test'
#         bboxes_fusion_method_results_dic = perform_bounding_boxes_fusion(parameters, models_selection_methods,
#                                                                         input_dataset_type, dataset_model_performance_metrics_dic)
#         processing_tasks.finish_task('Performing bounding boxes fusion methods')

#         logging_info(f'')
#         logging_info(f'Performing bounding boxes fusion methods')

#         for key, value in bboxes_fusion_method_results_dic.items():
#             logging_info(f'> {key}')
#             print(f'> {key}')
            
#             if 'voting_scheme' in key:
#                 logging_info(f'> affirmative_performance_metrics - precision: {value.affirmative_performance_metrics.get_model_precision()}')
#                 logging_info(f'> affirmative_performance_metrics - recall   : {value.affirmative_performance_metrics.get_model_recall()}')
#                 logging_info(f'> affirmative_performance_metrics - f1-score : {value.affirmative_performance_metrics.get_model_f1_score()}')
#                 logging_info('')
#                 logging_info(f'> consensus_performance_metrics - precision  : {value.consensus_performance_metrics.get_model_precision()}')
#                 logging_info(f'> consensus_performance_metrics - recall     : {value.consensus_performance_metrics.get_model_recall()}')
#                 logging_info(f'> consensus_performance_metrics - f1-score   : {value.consensus_performance_metrics.get_model_f1_score()}')
#                 logging_info('')
#                 logging_info(f'> unanimous_performance_metrics - precision  : {value.unanimous_performance_metrics.get_model_precision()}')
#                 logging_info(f'> unanimous_performance_metrics - recall     : {value.unanimous_performance_metrics.get_model_recall()}')
#                 logging_info(f'> unanimous_performance_metrics - f1-score   : {value.unanimous_performance_metrics.get_model_f1_score()}')
#                 logging_info('')

#             if 'weighted_boxes_fusion' in key:
#                 logging_info(f'> weighted_boxes_fusion - precision  : {value.wbf_metrics.get_model_precision()}')
#                 logging_info(f'> weighted_boxes_fusion - recall     : {value.wbf_metrics.get_model_recall()}')
#                 logging_info(f'> weighted_boxes_fusion - f1-score   : {value.wbf_metrics.get_model_f1_score()}')
#                 logging_info('')
#                 print(f'> weighted_boxes_fusion - precision  : {value.wbf_metrics.get_model_precision()}')
#                 print(f'> weighted_boxes_fusion - recall     : {value.wbf_metrics.get_model_recall()}')
#                 print(f'> weighted_boxes_fusion - f1-score   : {value.wbf_metrics.get_model_f1_score()}')
#                 print(f'')
    
#     # finishing model training 
#     logging_info('')
#     logging_info('Finished the computing of the Model Clustering based on Diversity Measures' + LINE_FEED)
#     print('Finished the computing of Model Clustering based on Diversity Measures')

#     # printing tasks summary 
#     processing_tasks.finish_processing()
#     logging_info(processing_tasks.to_string())


# ###########################################
# Methods of Level 2
# ###########################################

def get_parameters(full_path_project, parameters_filename):
    '''
    Get dictionary parameters for processing
    '''    
    # getting parameters 
    path_and_parameters_filename = os.path.join(full_path_project, parameters_filename)
    parameters = Utils.read_json_parameters(path_and_parameters_filename)

    # returning parameters 
    return parameters

# def arrange_paths_and_folders_according_to_os_running(parameters, os_type):
#     if os_type == "windows":
#         parameters['processing']['research_root_folder'] = parameters['processing']['research_root_folder_windows']
#         parameters['processing']['project_name_folder'] = parameters['processing']['project_name_folder_windows']
#         parameters['results']['main_folder'] = parameters['results']['main_folder_windows']
#     else:
#         parameters['processing']['research_root_folder'] = parameters['processing']['research_root_folder_cenapad']
#         parameters['processing']['project_name_folder'] = parameters['processing']['project_name_folder_cenapad']
#         parameters['results']['main_folder'] = parameters['results']['main_folder_cenapad']

#     print(f'Operating System: {os_type}')
#     print(f"Research Root Folder: {parameters['processing']['research_root_folder']}")  
#     print(f"Results Main Folder: {parameters['results']['main_folder']}")
#     logging_info(f'Operating System: {os_type}')
#     logging_info(f"Research Root Folder: {parameters['processing']['research_root_folder']}")
#     logging_info(f"Results Main Folder: {parameters['results']['main_folder']}")
#     print(f'')
#     logging_info(f'')
    
# def get_running_id(parameters):
#     '''
#     Get last running id to calculate the current id
#     '''    

#     # setting control filename 
#     running_control_filename = os.path.join(
#         parameters['processing']['research_root_folder'],
#         parameters['processing']['project_name_folder'],
#         parameters['processing']['running_control_filename'],
#     )

#     # getting control info 
#     running_control = Utils.read_json_parameters(running_control_filename)

#     # calculating the current running id 
#     running_control['last_running_id'] = int(running_control['last_running_id']) + 1

#     # updating running control file 
#     running_id = int(running_control['last_running_id'])

#     # saving file 
#     Utils.save_text_file(running_control_filename, \
#                          Utils.get_pretty_json(running_control), 
#                          NEW_FILE)

#     # updating running id in the processing parameters 
#     parameters['processing']['running_id'] = running_id
#     parameters['processing']['running_id_text'] = 'running-' + f'{running_id:04}'

#     # returning the current running id
#     return running_id

# def set_result_folders(parameters, diversity_experiment, short_diversity_measure):
#     '''
#     Set folder name of output results
#     '''

#     # creating results folders 
#     main_folder = os.path.join(
#         parameters['processing']['research_root_folder'],     
#         parameters['results']['main_folder']
#     )
#     parameters['results']['main_folder'] = main_folder
#     Utils.create_directory(main_folder)

#     # setting and creating model folder 
#     parameters['results']['model_folder'] = parameters['neural_network_model']['model_name']
#     model_folder = os.path.join(
#         main_folder,
#         parameters['results']['model_folder']
#     )
#     parameters['results']['model_folder'] = model_folder
#     Utils.create_directory(model_folder)

#     # setting and creating experiment folder
#     experiment_folder = os.path.join(
#         model_folder,        
#         parameters['input']['experiment']['id'] + '-' + diversity_experiment
#     )
#     parameters['results']['experiment_folder'] = experiment_folder
#     Utils.create_directory(experiment_folder)

#     # setting and creating action folder of training
#     action_folder = os.path.join(
#         experiment_folder,
#         parameters['results']['action_folder']
#     )
#     parameters['results']['action_folder'] = action_folder
#     Utils.create_directory(action_folder)

#     # setting and creating running folder 
#     running_id = parameters['processing']['running_id']
#     running_id_text = 'running-' + f'{running_id:04}'
#     input_image_size = str(parameters['input']['input_dataset']['input_image_size'])
#     # parameters['results']['running_folder'] = running_id_text + "-" + input_image_size + 'x' + input_image_size + "-" + short_diversity_measure
#     parameters['results']['running_folder'] = running_id_text + "-" + short_diversity_measure
#     running_folder = os.path.join(
#         action_folder,
#         parameters['results']['running_folder']
#     )
#     parameters['results']['running_folder'] = running_folder
#     Utils.create_directory(running_folder)

#     # setting and creating others specific folders
#     processing_parameters_folder = os.path.join(
#         running_folder,
#         parameters['results']['processing_parameters_folder']
#     )
#     parameters['results']['processing_parameters_folder'] = processing_parameters_folder
#     Utils.create_directory(processing_parameters_folder)

#     log_folder = os.path.join(
#         running_folder,
#         parameters['results']['log_folder']
#     )
#     parameters['results']['log_folder'] = log_folder
#     Utils.create_directory(log_folder)

#     performance_metrics_folder = os.path.join(
#         running_folder,
#         parameters['results']['performance_metrics_folder']
#     )
#     parameters['results']['performance_metrics_folder'] = performance_metrics_folder
#     Utils.create_directory(performance_metrics_folder)

#     if parameters['input']['object_detection_models_selection_methods']['hierarchical_clustering_based_on_diversity_measure']['apply']:
#         m04_clustering_folder = os.path.join(
#             running_folder,
#             parameters['results']['m04_clustering_folder']
#         )
#         parameters['results']['m04_clustering_folder'] = m04_clustering_folder
#         Utils.create_directory(m04_clustering_folder)

#     if parameters['input']['object_detection_models_selection_methods']['hierarchical_clustering_based_on_diversity_measure_filtered']['apply']:
#         m05_clustering_filter_folder = os.path.join(
#             running_folder,
#             parameters['results']['m05_clustering_filter_folder']
#         )
#         parameters['results']['m05_clustering_filter_folder'] = m05_clustering_filter_folder
#         Utils.create_directory(m05_clustering_filter_folder)

#     if parameters['input']['object_detection_models_selection_methods']['hierarchical_clustering_based_on_diversity_measure_with_cluster_metric']['apply']:
#         m06_clustering_with_cluster_metric_folder = os.path.join(
#             running_folder,
#             parameters['results']['m06_clustering_with_cluster_metric_folder']
#         )
#         parameters['results']['m06_clustering_with_cluster_metric_folder'] = m06_clustering_with_cluster_metric_folder
#         Utils.create_directory(m06_clustering_with_cluster_metric_folder)

#     if parameters['input']['object_detection_models_selection_methods']['hierarchical_clustering_based_on_diversity_measure_filtered_with_cluster_metric']['apply']:
#         m07_clustering_filtered_with_cluster_metric_folder = os.path.join(
#             running_folder,
#             parameters['results']['m07_clustering_filtered_with_cluster_metric_folder']
#         )
#         parameters['results']['m07_clustering_filtered_with_cluster_metric_folder'] = m07_clustering_filtered_with_cluster_metric_folder
#         Utils.create_directory(m07_clustering_filtered_with_cluster_metric_folder)

#     if parameters['input']['object_detection_models_selection_methods']['hierarchical_clustering_based_on_diversity_measure_with_cluster_metric_in_dendograms_levels']['apply']:
#         m08_clustering_with_cluster_metric_folder_dendogram_levels_folder = os.path.join(
#             running_folder,
#             parameters['results']['m08_clustering_with_cluster_metric_folder_dendogram_levels_folder']
#         )
#         parameters['results']['m08_clustering_with_cluster_metric_folder_dendogram_levels_folder'] = m08_clustering_with_cluster_metric_folder_dendogram_levels_folder
#         Utils.create_directory(m08_clustering_with_cluster_metric_folder_dendogram_levels_folder)

#     if parameters['input']['object_detection_models_selection_methods']['hierarchical_clustering_based_on_average_iou_with_cluster_metric']['apply']:
#         m10_clustering_based_average_iou_with_cluster_metric_folder = os.path.join(
#             running_folder,
#             parameters['results']['m10_clustering_based_average_iou_with_cluster_metric_folder']
#         )
#         parameters['results']['m10_clustering_based_average_iou_with_cluster_metric_folder'] = m10_clustering_based_average_iou_with_cluster_metric_folder
#         Utils.create_directory(m10_clustering_based_average_iou_with_cluster_metric_folder)

#     if parameters['input']['object_detection_models_selection_methods']['hierarchical_clustering_based_on_average_iou_with_cluster_metric_one_cycle']['apply']:
#         m11_clustering_based_average_iou_with_cluster_metric_one_cycle_folder = os.path.join(
#             running_folder,
#             parameters['results']['m11_clustering_based_average_iou_with_cluster_metric_one_cycle_folder']
#         )
#         parameters['results']['m11_clustering_based_average_iou_with_cluster_metric_one_cycle_folder'] = m11_clustering_based_average_iou_with_cluster_metric_one_cycle_folder
#         Utils.create_directory(m11_clustering_based_average_iou_with_cluster_metric_one_cycle_folder)

#     if parameters['input']['object_detection_models_selection_methods']['hierarchical_clustering_based_on_average_iou_and_f1_score']['apply']:
#         m12_clustering_based_average_iou_and_f1_score_folder = os.path.join(
#             running_folder,
#             parameters['results']['m12_clustering_based_average_iou_and_f1_score_folder']
#         )
#         parameters['results']['m12_clustering_based_average_iou_and_f1_score_folder'] = m12_clustering_based_average_iou_and_f1_score_folder
#         Utils.create_directory(m12_clustering_based_average_iou_and_f1_score_folder)

#     if parameters['input']['object_detection_models_selection_methods']['hierarchical_clustering_based_on_average_iou_metric']['apply']:
#         m20_clustering_based_average_iou_folder = os.path.join(
#             running_folder,
#             parameters['results']['m20_clustering_based_average_iou_folder']
#         )
#         parameters['results']['m20_clustering_based_average_iou_folder'] = m20_clustering_based_average_iou_folder
#         Utils.create_directory(m20_clustering_based_average_iou_folder)

#     bboxes_fusion_folder = os.path.join(
#         running_folder,
#         parameters['results']['bboxes_fusion_folder']
#     )
#     parameters['results']['bboxes_fusion_folder'] = bboxes_fusion_folder
#     Utils.create_directory(bboxes_fusion_folder)

# def save_processing_parameters(parameters_filename, parameters):
#     '''
#     Update parameters file of the processing
#     '''

#     logging_info(f'')
#     logging_info(f'>> Save processing parameters of this running')

#     # setting full path and log folder  to write parameters file 
#     path_and_parameters_filename = os.path.join(
#         parameters['results']['processing_parameters_folder'], 
#         parameters_filename)

#     # saving current processing parameters in the log folder 
#     Utils.save_text_file(path_and_parameters_filename, \
#                         Utils.get_pretty_json(parameters), 
#                         NEW_FILE)

# def prepare_fusion_for_all_detectors(parameters, models_selection_methods):

#     print(f'preparing fusion for all detectors - start ')
#     models_selection_methods = {
#         'sm01-higher-avrgiou-f1': {}
#     }
#     models_selection_methods['sm01-higher-avrgiou-f1'] = {
#         'models_selection_method': ModelSelectionHigherDetectorAverageF1Score()
#     }
  
#     print(f'')
#     print(f'models_selection_methods: {models_selection_methods}')
#     for key, value in models_selection_methods.items():
#         print(f'key: {key} - value: {value}')
#         print(f'value["models_selection_method"]: {value["models_selection_method"]}')
#         print(f'value["models_selection_method"].selected_models: {value["models_selection_method"].selected_models}')
#         value["models_selection_method"].selected_models = []
#         for model_key, model_value in parameters['input']['object_detection_models'].items():
#             if model_value[1]:
#                 value["models_selection_method"].selected_models.append(model_value[0])
#         print(f'value["models_selection_method"].selected_models: {value["models_selection_method"].selected_models}')

#     print(f'preparing fusion for all detectors - end ')
#     return models_selection_methods

# ###########################################
# Main method
# ###########################################
if __name__ == '__main__':
    main()
