# Splunk DevOps Developer Guide

## Branch Workflow
- feature/* → develop → main

## Geliştirme
1. default/savedsearches.conf içinde aramalar yaz
2. default/data/ui/views/ klasörüne dashboard XML koy
3. git commit → PR aç

## Testler
- pytest üzerine kurulu SPL, XML ve lookup testleri otomatik çalışır

## Deploy
- develop → splunk-dev'e otomatik deploy
- main → splunk-prod'a otomatik deploy
