open_project -project {C:\Users\murat\Documents\GitHub\polarfire-soc-discovery-kit-reference-design\MPFS_DISCOVERY\designer\MPFS_DISCOVERY_KIT\MPFS_DISCOVERY_KIT_fp\MPFS_DISCOVERY_KIT.pro}\
         -connect_programmers {FALSE}
load_programming_data \
    -name {MPFS095T} \
    -fpga {C:\Users\murat\Documents\GitHub\polarfire-soc-discovery-kit-reference-design\MPFS_DISCOVERY\designer\MPFS_DISCOVERY_KIT\MPFS_DISCOVERY_KIT.map} \
    -header {C:\Users\murat\Documents\GitHub\polarfire-soc-discovery-kit-reference-design\MPFS_DISCOVERY\designer\MPFS_DISCOVERY_KIT\MPFS_DISCOVERY_KIT.hdr} \
    -snvm {C:\Users\murat\Documents\GitHub\polarfire-soc-discovery-kit-reference-design\MPFS_DISCOVERY\designer\MPFS_DISCOVERY_KIT\MPFS_DISCOVERY_KIT_snvm.efc} \
    -spm {C:\Users\murat\Documents\GitHub\polarfire-soc-discovery-kit-reference-design\MPFS_DISCOVERY\designer\MPFS_DISCOVERY_KIT\MPFS_DISCOVERY_KIT.spm} \
    -dca {C:\Users\murat\Documents\GitHub\polarfire-soc-discovery-kit-reference-design\MPFS_DISCOVERY\designer\MPFS_DISCOVERY_KIT\MPFS_DISCOVERY_KIT.dca}
export_single_ppd \
    -name {MPFS095T} \
    -file {C:\Users\murat\Documents\GitHub\polarfire-soc-discovery-kit-reference-design\MPFS_DISCOVERY\designer\MPFS_DISCOVERY_KIT\MPFS_DISCOVERY_KIT.ppd}

save_project
close_project
