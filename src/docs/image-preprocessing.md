# Image Preprocessing 

In this section, we describe the steps to prepare the annotated image dataset from annotation tools into a standardized structure for detectors.

## Image dataset folder
The folder structure must be as in the sample below:


🗂️ dataset (Folder name of the all possible image datasets) <br>
┣  📂 dataset-name (Image dataset folder name for a specific detection problem) <br>
┃  ┣  📂 annotation-tool-name (Annotation folder name) <br>
┃  ┃  ┣  🗜️ zipped-image-filename-01.tar <br>
┃  ┃  ┣  🗜️ zipped-image-filename-02.tar <br>
┃  ┃  ┣  🗜️ zipped-image-filename-03.tar <br>
┃  ┃  ┣  ... <br>
┃  ┃  ┗ 🗜️ zipped-image-filename-nn.tar <br>


## Zipped annotated image files 

Unpack the zipped files into new folders. The folder structure for one zipped file from the Supervisely tool is presented below:

... <br>
🗂️ zipped-image-filename-01 <br>
┣  📂 ann (Image annotation files) <br>
┣  📂 img (Image files) <br>
┣  📂 img_info ann (Image information files) <br>



<!-- ┣  📂 [pure-culture-P.pachyrhizi-blue](pure-culture-P.pachyrhizi-blue)<br>┃ ┣ 🏞️ Ferrugem com lam azul de algodao_Image020_ch00_SV.jpg<br>┃ ┣ 🏞️ Ferrugem com lam azul de algodao_Image042_ch00_SV.jpg<br>┃ ┣ 🏞️ Ferrugem com lam azul de algodao_Image052_ch00_SV.jpg<br>┃ ┣ 🏞️ Ferrugem com lam azul de algodao_Image086_ch00_SV.jpg<br>┃ ┗ ... 196 more<br>┣  📂 [pure-culture-P.pachyrhizi-glicerol](pure-culture-P.pachyrhizi-glicerol)<br>┃ ┣ 🏞️ Ferrrugem_Image105_ch00_SV.jpg<br>┃ ┣ 🏞️ Ferrrugem_Image064_ch00_SV.jpg<br>┃ ┣ 🏞️ Ferrrugem_Image168_ch00_SV.jpg<br>┃ ┣ 🏞️ Ferrrugem_Image009_ch00_SV.jpg<br>┃ ┗ ... 184 more<br>┣  📂 [pure-culture-B.orizae-blue](pure-culture-B.orizae-blue)<br>┃ ┣ 🏞️ B. orizae corante azul_Image197_ch00_SV.jpg<br>┃ ┣ 🏞️ B. orizae corante azul_Image193_ch00_SV.jpg<br>┃ ┣ 🏞️ B. orizae corante azul_Image186_ch00_SV.jpg<br>┃ ┣ 🏞️ B. orizae corante azul_Image125_ch00_SV.jpg<br>┃ ┗ ... 155 more<br>┣  📂 [pure_culture_B.orizae-glicerol](pure_culture_B.orizae-glicerol)<br>┃ ┣ 🏞️ B. orizae glicerol_Image084_ch00_SV.jpg<br>┃ ┣ 🏞️ B. orizae glicerol_Image153_ch00_SV.jpg<br>┃ ┣ 🏞️ B. orizae glicerol_Image032_ch00_SV.jpg<br>┃ ┣ 🏞️ B. orizae glicerol_Image131_ch00_SV.jpg<br>┃ ┗ ... 137 more<br><br> -->



<!-- ## Acessing the Creating and 
1. Access the 'dataset' folder 
2. Create a new dataset folder 
3. Ac -->

[← Back to README](/README.md)

