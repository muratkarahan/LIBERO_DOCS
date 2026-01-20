open_project -project {C:\Users\murat\Documents\GitHub\icicle-kit-reference-design\MPFS_ICICLE_ES\designer\MPFS_ICICLE_KIT_BASE_DESIGN\MPFS_ICICLE_KIT_BASE_DESIGN_fp\MPFS_ICICLE_KIT_BASE_DESIGN.pro}\
         -connect_programmers {FALSE}
load_programming_data \
    -name {MPFS250T_ES} \
    -fpga {C:\Users\murat\Documents\GitHub\icicle-kit-reference-design\MPFS_ICICLE_ES\designer\MPFS_ICICLE_KIT_BASE_DESIGN\MPFS_ICICLE_KIT_BASE_DESIGN.map} \
    -header {C:\Users\murat\Documents\GitHub\icicle-kit-reference-design\MPFS_ICICLE_ES\designer\MPFS_ICICLE_KIT_BASE_DESIGN\MPFS_ICICLE_KIT_BASE_DESIGN.hdr} \
    -snvm {C:\Users\murat\Documents\GitHub\icicle-kit-reference-design\MPFS_ICICLE_ES\designer\MPFS_ICICLE_KIT_BASE_DESIGN\MPFS_ICICLE_KIT_BASE_DESIGN_snvm.efc} \
    -spm {C:\Users\murat\Documents\GitHub\icicle-kit-reference-design\MPFS_ICICLE_ES\designer\MPFS_ICICLE_KIT_BASE_DESIGN\MPFS_ICICLE_KIT_BASE_DESIGN.spm} \
    -dca {C:\Users\murat\Documents\GitHub\icicle-kit-reference-design\MPFS_ICICLE_ES\designer\MPFS_ICICLE_KIT_BASE_DESIGN\MPFS_ICICLE_KIT_BASE_DESIGN.dca}
export_single_ppd \
    -name {MPFS250T_ES} \
    -file {C:\Users\murat\Documents\GitHub\icicle-kit-reference-design\MPFS_ICICLE_ES\designer\MPFS_ICICLE_KIT_BASE_DESIGN\MPFS_ICICLE_KIT_BASE_DESIGN.ppd}

save_project
close_project
