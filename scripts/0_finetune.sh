export CUDA_VISIBLE_DEVICES=1
#export NPROC_PER_NODE=2
#export NCCL_P2P_DISABLE=1

# ["plaintiff", "defendant"]
choice="defendant"
CFG_PATH="./cfgs/${choice}_model.py"

xtuner train $CFG_PATH --deepspeed deepspeed_zero3
