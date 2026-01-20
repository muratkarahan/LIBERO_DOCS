set_device -family {PolarFireSoC} -die {MPFS250TS} -speed {-1}
read_adl {C:\Users\murat\Documents\GitHub\polarfire-soc-video-kit-reference-design\VKPFSOC_H264_MM\designer\VKPFSOC_H264_MM\VKPFSOC_H264_MM.adl}
read_afl {C:\Users\murat\Documents\GitHub\polarfire-soc-video-kit-reference-design\VKPFSOC_H264_MM\designer\VKPFSOC_H264_MM\VKPFSOC_H264_MM.afl}
map_netlist
read_sdc {C:\Users\murat\Documents\GitHub\polarfire-soc-video-kit-reference-design\VKPFSOC_H264_MM\constraint\VKPFSOC_H264_MM_derived_constraints.sdc}
read_sdc {C:\Users\murat\Documents\GitHub\polarfire-soc-video-kit-reference-design\VKPFSOC_H264_MM\constraint\user.sdc}
read_sdc {C:\Users\murat\Documents\GitHub\polarfire-soc-video-kit-reference-design\VKPFSOC_H264_MM\constraint\scaler_constraint.sdc}
check_constraints {C:\Users\murat\Documents\GitHub\polarfire-soc-video-kit-reference-design\VKPFSOC_H264_MM\constraint\placer_sdc_errors.log}
estimate_jitter -report {C:\Users\murat\Documents\GitHub\polarfire-soc-video-kit-reference-design\VKPFSOC_H264_MM\designer\VKPFSOC_H264_MM\place_and_route_jitter_report.txt}
write_sdc -mode layout {C:\Users\murat\Documents\GitHub\polarfire-soc-video-kit-reference-design\VKPFSOC_H264_MM\designer\VKPFSOC_H264_MM\place_route.sdc}
