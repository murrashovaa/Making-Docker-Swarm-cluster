# Отчет по практической работе 3. Развертывание в кластере Docker Swarm

## Создание трех ВМ с IP-адресами

main: 192.168.56.102 (менеджер)
node01: 192.168.56.66 (воркер)
node02: 192.168.56.69 (воркер)

## 1. Собрать образ простого web-сервиса, выводящего в браузере ваше имя и версию приложения.

Пункт 1 представлен в виде прикрепленных в директории файлов

## 2. Создать кластер Docker Swarm на двух или более узлах с одним менеджер-узлом.

murashovava@main:~$ docker swarm init --advertise-addr 192.168.56.102

docker swarm join --token SWMTKN-1-2bux72c50pdwuv0ckm37vxvtpqskjf9sahcyyok5nkphmdwfkx-c7bmi3otn9gpyj70bjh5zsro3 192.168.56.102:2377

murashovava@main:~$ docker node ls
ID                            HOSTNAME   STATUS    AVAILABILITY   MANAGER STATUS   ENGINE VERSION
pmowzk5kdqc50l9o0fiqr03nh *   main       Ready     Active         Leader           28.2.2
yvx2igmdqfvjopp5g813yzjca     node01     Ready     Active                          28.5.1
2jmxutfrrqk4yk39lavianj9p     node02     Ready     Active                          28.2.2

## 3. Развернуть в кластере пять реплик приложения, при этом на менеджер-узле реплики создаваться не должны.

murashovava@main:~$ docker node update --label-add node.role=manager main
main

murashovava@main:~$ docker service create \
  --name pr3 \
  --replicas 5 \
  --constraint 'node.role!=manager' \
  --publish 8080:8080 \
  murashovava/pr3:v1.0
my40ennsrw6pzs9zcfl6k8gfi
overall progress: 5 out of 5 tasks 
1/5: running   
2/5: running   
3/5: running   
4/5: running   
5/5: running   
verify: Service my40ennsrw6pzs9zcfl6k8gfi converged 

murashovava@main:~$ docker service ps pr3
ID             NAME      IMAGE                  NODE      DESIRED STATE   CURRENT STATE                ERROR     PORTS
lj8kmmyiqtsg   pr3.1     murashovava/pr3:v1.0   node01    Running         Running about a minute ago             
v388c5nvj5ut   pr3.2     murashovava/pr3:v1.0   node02    Running         Running about a minute ago             
dbttgcgg1rdq   pr3.3     murashovava/pr3:v1.0   node01    Running         Running about a minute ago             
yqjizyog3rv4   pr3.4     murashovava/pr3:v1.0   node01    Running         Running about a minute ago             
nqfti7b1hlb2   pr3.5     murashovava/pr3:v1.0   node02    Running         Running about a minute ago             

## 4. Проверить доступность сервиса в браузере.

См. прикрепленный скриншот

## 5. Масштабировать сервис на 6 реплик.

murashovava@main:~$ docker service scale pr3=6
pr3 scaled to 6
overall progress: 6 out of 6 tasks 
1/6: running   
2/6: running   
3/6: running   
4/6: running   
5/6: running   
6/6: running   
verify: Service pr3 converged 

murashovava@main:~$ docker service ps pr3
ID             NAME      IMAGE                  NODE      DESIRED STATE   CURRENT STATE            ERROR     PORTS
lj8kmmyiqtsg   pr3.1     murashovava/pr3:v1.0   node01    Running         Running 5 minutes ago              
v388c5nvj5ut   pr3.2     murashovava/pr3:v1.0   node02    Running         Running 5 minutes ago              
dbttgcgg1rdq   pr3.3     murashovava/pr3:v1.0   node01    Running         Running 5 minutes ago              
yqjizyog3rv4   pr3.4     murashovava/pr3:v1.0   node01    Running         Running 5 minutes ago              
nqfti7b1hlb2   pr3.5     murashovava/pr3:v1.0   node02    Running         Running 5 minutes ago              
ov2mr7so56p2   pr3.6     murashovava/pr3:v1.0   node02    Running         Running 37 seconds ago             

## 6. Установить для сервиса квоту на занимаемую память.

murashovava@main:~$ docker service update --limit-memory 512M --reserve-memory 256M pr3
pr3
overall progress: 6 out of 6 tasks 
1/6: running   [==================================================>] 
2/6: running   [==================================================>] 
3/6: running   [==================================================>] 
4/6: running   [==================================================>] 
5/6: running   [==================================================>] 
6/6: running   [==================================================>] 
verify: Service pr3 converged 

## 7. Собрать обновленный образ сервиса с новым номером версии.

Образ был собран при помощи скрипта из файла build.sh 

## 8. Выполнить на кластере последовательное обновление сервиса (rolling update) со следующими параметрами: интервал 10 секунд, параллелизм: 2.

murashovava@main:~$ docker service update \
--image murashovava/pr3:v1.1 \
--update-parallelism 2 \
--update-delay 10s \
pr3
pr3
overall progress: 6 out of 6 tasks 
1/6: running   [==================================================>] 
2/6: running   [==================================================>] 
3/6: running   [==================================================>] 
4/6: running   [==================================================>] 
5/6: running   [==================================================>] 
6/6: running   [==================================================>] 
verify: Service pr3 converged 

## 9. Проверить успешность обновления в браузере.

murashovava@main:~$ docker service ps pr3
ID             NAME        IMAGE                  NODE      DESIRED STATE   CURRENT STATE            ERROR     PORTS
qay1oridry87   pr3.1       murashovava/pr3:v1.1   node02    Running         Running 5 minutes ago              
viwudpanqr6k    \_ pr3.1   murashovava/pr3:v1.0   node01    Shutdown        Shutdown 5 minutes ago             
lj8kmmyiqtsg    \_ pr3.1   murashovava/pr3:v1.0   node01    Shutdown        Shutdown 7 minutes ago             
hkkea3y8532t   pr3.2       murashovava/pr3:v1.1   node02    Running         Running 4 minutes ago              
wgbjrl24y364    \_ pr3.2   murashovava/pr3:v1.1   node01    Shutdown        Shutdown 4 minutes ago             
hxd9ptxo4agt    \_ pr3.2   murashovava/pr3:v1.0   node02    Shutdown        Shutdown 5 minutes ago             
v388c5nvj5ut    \_ pr3.2   murashovava/pr3:v1.0   node02    Shutdown        Shutdown 8 minutes ago             
4xcpx3kaspi2   pr3.3       murashovava/pr3:v1.1   node02    Running         Running 5 minutes ago              
lhopghiou8by    \_ pr3.3   murashovava/pr3:v1.0   node01    Shutdown        Shutdown 5 minutes ago             
dbttgcgg1rdq    \_ pr3.3   murashovava/pr3:v1.0   node01    Shutdown        Shutdown 7 minutes ago             
0vh0jsrdv7ef   pr3.4       murashovava/pr3:v1.1   node02    Running         Running 4 minutes ago              
5ydnu0tyh6zx    \_ pr3.4   murashovava/pr3:v1.1   node01    Shutdown        Shutdown 4 minutes ago             
o09rfbf6we67    \_ pr3.4   murashovava/pr3:v1.0   node01    Shutdown        Shutdown 4 minutes ago             
yqjizyog3rv4    \_ pr3.4   murashovava/pr3:v1.0   node01    Shutdown        Shutdown 8 minutes ago             
15mkc8fxguzq   pr3.5       murashovava/pr3:v1.1   node02    Running         Running 5 minutes ago              
py09jywwqfgh    \_ pr3.5   murashovava/pr3:v1.0   node02    Shutdown        Shutdown 5 minutes ago             
nqfti7b1hlb2    \_ pr3.5   murashovava/pr3:v1.0   node02    Shutdown        Shutdown 7 minutes ago             
mnbh2ib3rbw6   pr3.6       murashovava/pr3:v1.1   node02    Running         Running 4 minutes ago              
3z8rgwteypht    \_ pr3.6   murashovava/pr3:v1.1   node01    Shutdown        Shutdown 4 minutes ago             
wo1ssxie8pq7    \_ pr3.6   murashovava/pr3:v1.0   node02    Shutdown        Shutdown 5 minutes ago             
ov2mr7so56p2    \_ pr3.6   murashovava/pr3:v1.0   node02    Shutdown        Shutdown 8 minutes ago    

## 10. Выполнить откат обновлений.

murashovava@main:~$ docker service rollback pr3
pr3
rollback: manually requested rollback 
overall progress: rolling back update: 6 out of 6 tasks 
1/6: running   [==================================================>] 
2/6: running   [==================================================>] 
3/6: running   [==================================================>] 
4/6: running   [==================================================>] 
5/6: running   [==================================================>] 
6/6: running   [==================================================>] 
verify: Service pr3 converged 