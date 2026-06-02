import re

path = r'E:\ZCode\PMassistant\output\prototype\huanweiyun\web\prototype-huanweiyun-web.html'
with open(path, 'r', encoding='utf-8') as f:
    html = f.read()

# Find the page1 div and replace its entire content
old_start = '<div class="panel-page" id="page1">'
old_end = '<div class="rate-legend">'
# Find positions
si = html.find(old_start)
if si == -1:
    print("ERROR: page1 start not found")
    exit(1)

# Find the closing </div> for page1 - it's after rate-legend
ei = html.find('</div>\n              </div>\n            </div>\n          </div>', si)
if ei == -1:
    print("ERROR: page1 end not found")
    exit(1)

old_block = html[si:ei + len('</div>\n              </div>')]

new_block = '''<div class="panel-page" id="page1">
                <div class="stat-cards">
                  <div class="stat-card card-blue">
                    <div class="sc-head"><span class="sc-title">机扫</span><span class="sc-tag tag-blue">今日</span></div>
                    <div class="sc-rate rate-warn">0%</div>
                    <div class="sc-metrics">
                      <div class="sc-row"><span>作业完成率</span><span>0%</span></div>
                      <div class="sc-row"><span>总里程</span><span>0.00km</span></div>
                      <div class="sc-row"><span>应作业</span><span>2.72km</span></div>
                      <div class="sc-row"><span>实际作业</span><span>0.00km</span></div>
                    </div>
                  </div>
                  <div class="stat-card card-orange">
                    <div class="sc-head"><span class="sc-title">洒水</span><span class="sc-tag tag-orange">今日</span></div>
                    <div class="sc-rate rate-zero">0%</div>
                    <div class="sc-metrics">
                      <div class="sc-row"><span>作业完成率</span><span>0%</span></div>
                      <div class="sc-row"><span>总里程</span><span>0.00km</span></div>
                      <div class="sc-row"><span>应作业</span><span>0.00km</span></div>
                      <div class="sc-row"><span>实际作业</span><span>0.00km</span></div>
                    </div>
                  </div>
                </div>
                <div class="filter-count" id="filterBar">
                  <div class="fc-item active" onclick="filterTasks(this,'all')">全部<span class="fc-num">8</span></div>
                  <div class="fc-item" onclick="filterTasks(this,'completed')">已完成<span class="fc-num">3</span></div>
                  <div class="fc-item" onclick="filterTasks(this,'uncompleted')">未完成<span class="fc-num">5</span></div>
                </div>
                <div id="taskList">
                  <div class="task-card" data-status="completed">
                    <div class="tc-status-bar bar-done"></div>
                    <div class="tc-body">
                      <div class="tc-top"><div class="tc-name">南海大道（金星路口至坡巷路口）</div><div class="tc-pct pct-done">100%</div></div>
                      <div class="tc-meta"><span>SD15-A003</span><span>07:00-08:30</span><span>2.72km</span></div>
                      <div class="tc-progress"><div class="tc-progress-bar" style="width:100%;background:linear-gradient(90deg,#04ad8f,#73d13d)"></div></div>
                    </div>
                  </div>
                  <div class="task-card" data-status="completed">
                    <div class="tc-status-bar bar-done"></div>
                    <div class="tc-body">
                      <div class="tc-top"><div class="tc-name">滨海大道（明珠路口至龙昆路口）</div><div class="tc-pct pct-done">100%</div></div>
                      <div class="tc-meta"><span>SD15-A003</span><span>06:30-07:00</span><span>1.80km</span></div>
                      <div class="tc-progress"><div class="tc-progress-bar" style="width:100%;background:linear-gradient(90deg,#04ad8f,#73d13d)"></div></div>
                    </div>
                  </div>
                  <div class="task-card" data-status="completed">
                    <div class="tc-status-bar bar-done"></div>
                    <div class="tc-body">
                      <div class="tc-top"><div class="tc-name">国兴大道（蓝天路口至五指山路口）</div><div class="tc-pct pct-done">100%</div></div>
                      <div class="tc-meta"><span>SD15-A001</span><span>05:30-06:30</span><span>3.20km</span></div>
                      <div class="tc-progress"><div class="tc-progress-bar" style="width:100%;background:linear-gradient(90deg,#04ad8f,#73d13d)"></div></div>
                    </div>
                  </div>
                  <div class="task-card" data-status="uncompleted">
                    <div class="tc-status-bar bar-working"></div>
                    <div class="tc-body">
                      <div class="tc-top"><div class="tc-name">清扫路线-A（长流片区）</div><div class="tc-pct pct-working">60%</div></div>
                      <div class="tc-meta"><span>SD15-A001</span><span>08:02 进行中</span><span>2.16/3.60km</span></div>
                      <div class="tc-progress"><div class="tc-progress-bar" style="width:60%;background:linear-gradient(90deg,#1890ff,#36cfc9)"></div></div>
                    </div>
                  </div>
                  <div class="task-card" data-status="uncompleted">
                    <div class="tc-status-bar bar-working"></div>
                    <div class="tc-body">
                      <div class="tc-top"><div class="tc-name">清扫路线-B（秀英片区）</div><div class="tc-pct pct-working">45%</div></div>
                      <div class="tc-meta"><span>SD15-A002</span><span>08:30 进行中</span><span>1.35/3.00km</span></div>
                      <div class="tc-progress"><div class="tc-progress-bar" style="width:45%;background:linear-gradient(90deg,#1890ff,#36cfc9)"></div></div>
                    </div>
                  </div>
                  <div class="task-card" data-status="uncompleted">
                    <div class="tc-status-bar bar-pending"></div>
                    <div class="tc-body">
                      <div class="tc-top"><div class="tc-name">清扫路线-D（琼山片区）</div><div class="tc-pct pct-pending">待执行</div></div>
                      <div class="tc-meta"><span>SD15-A004</span><span>计划 10:00</span><span>0/2.80km</span></div>
                      <div class="tc-progress"><div class="tc-progress-bar" style="width:0%;background:#d48806"></div></div>
                    </div>
                  </div>
                  <div class="task-card" data-status="uncompleted">
                    <div class="tc-status-bar bar-alert"></div>
                    <div class="tc-body">
                      <div class="tc-top"><div class="tc-name">清扫路线-E（美兰片区）</div><div class="tc-pct pct-alert">中断</div></div>
                      <div class="tc-meta"><span>SD15-A005</span><span>09:00 中断</span><span>0.98/2.50km</span></div>
                      <div class="tc-progress"><div class="tc-progress-bar" style="width:35%;background:#f5222d"></div></div>
                    </div>
                  </div>
                  <div class="task-card" data-status="uncompleted">
                    <div class="tc-status-bar bar-working"></div>
                    <div class="tc-body">
                      <div class="tc-top"><div class="tc-name">龙昆南路（城西路口至凤翔路口）</div><div class="tc-pct pct-working">72%</div></div>
                      <div class="tc-meta"><span>SD15-A002</span><span>07:00 进行中</span><span>2.30/3.20km</span></div>
                      <div class="tc-progress"><div class="tc-progress-bar" style="width:72%;background:linear-gradient(90deg,#1890ff,#36cfc9)"></div></div>
                    </div>
                  </div>
                </div>
                <div class="rate-legend"><span><span class="rl-dot rl-red"></span>完成率=0%</span><span><span class="rl-dot rl-orange"></span>完成率<90%</span><span><span class="rl-dot rl-green"></span>完成率≥90%</span></div>
              </div>'''

# We need to find and replace from page1 start to the closing div
# Strategy: find the page1 div start, then find its matching closing div
idx_start = html.find('<div class="panel-page" id="page1">')
# Find rate-legend closing which is near the end of page1
idx_legend = html.find('完成率≥90%</span></div>', idx_start)
idx_end = html.find('</div>', idx_legend) + len('</div>')

html = html[:idx_start] + new_block + html[idx_end:]

with open(path, 'w', encoding='utf-8') as f:
    f.write(html)

print(f'Done! Replaced page1 content. idx_start={idx_start}, idx_end={idx_end}')
