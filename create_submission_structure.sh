#!/bin/sh

set -eu

if [ "${1:-}" = "" ]; then
  echo "用法: sh create_submission_structure.sh 作品编号"
  exit 1
fi

WORK_ID="$1"
ROOT_DIR="${WORK_ID}-参赛总文件夹"

mkdir -p "${ROOT_DIR}/${WORK_ID}-01作品与答辩材料"
mkdir -p "${ROOT_DIR}/${WORK_ID}-02素材与源码"
mkdir -p "${ROOT_DIR}/${WORK_ID}-03设计与开发文档"
mkdir -p "${ROOT_DIR}/${WORK_ID}-04作品演示视频"

echo "已创建提交目录：${ROOT_DIR}"
echo "请将答辩材料、源码压缩包、开发文档和演示视频分别放入四个子目录。"
