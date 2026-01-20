new_project \
         -name {VKPFSOC_H264_MM} \
         -location {C:\Users\murat\Documents\GitHub\polarfire-soc-video-kit-reference-design\VKPFSOC_H264_MM\designer\VKPFSOC_H264_MM\VKPFSOC_H264_MM_fp} \
         -mode {chain} \
         -connect_programmers {FALSE}
add_actel_device \
         -device {MPFS250TS} \
         -name {MPFS250TS}
enable_device \
         -name {MPFS250TS} \
         -enable {TRUE}
save_project
close_project
