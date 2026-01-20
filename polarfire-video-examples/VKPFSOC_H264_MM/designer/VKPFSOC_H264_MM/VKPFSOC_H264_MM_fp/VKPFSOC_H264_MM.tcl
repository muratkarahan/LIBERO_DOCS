open_project -project {C:\Users\murat\Documents\GitHub\polarfire-soc-video-kit-reference-design\VKPFSOC_H264_MM\designer\VKPFSOC_H264_MM\VKPFSOC_H264_MM_fp\VKPFSOC_H264_MM.pro}\
         -connect_programmers {FALSE}
load_programming_data \
    -name {MPFS250TS} \
    -fpga {C:\Users\murat\Documents\GitHub\polarfire-soc-video-kit-reference-design\VKPFSOC_H264_MM\designer\VKPFSOC_H264_MM\VKPFSOC_H264_MM.map} \
    -header {C:\Users\murat\Documents\GitHub\polarfire-soc-video-kit-reference-design\VKPFSOC_H264_MM\designer\VKPFSOC_H264_MM\VKPFSOC_H264_MM.hdr} \
    -snvm {C:\Users\murat\Documents\GitHub\polarfire-soc-video-kit-reference-design\VKPFSOC_H264_MM\designer\VKPFSOC_H264_MM\VKPFSOC_H264_MM_snvm.efc} \
    -spm {C:\Users\murat\Documents\GitHub\polarfire-soc-video-kit-reference-design\VKPFSOC_H264_MM\designer\VKPFSOC_H264_MM\VKPFSOC_H264_MM.spm} \
    -dca {C:\Users\murat\Documents\GitHub\polarfire-soc-video-kit-reference-design\VKPFSOC_H264_MM\designer\VKPFSOC_H264_MM\VKPFSOC_H264_MM.dca}
export_single_ppd \
    -name {MPFS250TS} \
    -file {C:\Users\murat\Documents\GitHub\polarfire-soc-video-kit-reference-design\VKPFSOC_H264_MM\designer\VKPFSOC_H264_MM\VKPFSOC_H264_MM.ppd}

save_project
close_project
