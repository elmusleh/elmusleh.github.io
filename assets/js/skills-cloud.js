document.addEventListener("DOMContentLoaded", function() {
  var container = document.getElementById('cv-skills-cloud');
  if (!container) return;

  var feedUrl = container.getAttribute('data-feed-url');
  var skillsUrl = container.getAttribute('data-skills-url');

  var CATEGORIES = [
    {
      title: 'Core Software Engineering',
      skills: ['C#', '.NET', 'C++', 'C', 'Python', 'TypeScript', 'JavaScript', 'OOP', 'Multithreading', 'Unit Testing']
    },
    {
      title: 'Robotics & Control',
      skills: ['ROS 2', 'Nav2', 'Gazebo', 'SLAM', 'Autonomous Navigation', 'PID Control', 'Computer Vision', 'MediaPipe', 'OpenCV', 'MuJoCo', 'Robot Arm', 'Sensor Fusion']
    },
    {
      title: 'Hardware & Embedded Systems',
      skills: ['Embedded Systems', 'STM32', 'ARM Cortex-M', 'FreeRTOS', 'ESP32', 'ATmega328p', 'CAN Bus', 'Vector CANalyzer', 'MATLAB', 'Simulink', 'Model-Based Design', 'MIL/HIL Testing', 'IMU', 'NVIDIA Jetson']
    },
    {
      title: 'Architecture & Protocols',
      skills: ['SOLID Principles', 'State Machine', 'Requirements Traceability', 'TCP/IP', 'Bluetooth', 'Neo4j', 'GraphQL', 'PostgreSQL', 'SQLite', 'Supabase']
    },
    {
      title: 'Modern Dev & CI/CD',
      skills: ['Linux', 'Git', 'GitHub Actions', 'Docker', 'CI/CD', 'Jira', 'Confluence', 'Agile', 'Visual Studio']
    },
    {
      title: 'AI, Web & Automation',
      skills: ['Claude', 'MCP', 'LLM', 'Generative AI', 'RAG', 'AI-Assisted Development', 'React', 'Svelte', 'Next.js', 'Flask']
    }
  ];

  function createBadge(skill, count) {
    var a = document.createElement('a');
    a.href = skillsUrl + '?tag=' + encodeURIComponent(skill);
    a.className = 'cv-skill-badge';
    a.title = count + ' linked ' + (count === 1 ? 'page' : 'pages');

    a.appendChild(document.createTextNode(skill));

    var chip = document.createElement('span');
    chip.className = 'skill-count';
    chip.textContent = count;
    a.appendChild(chip);

    return a;
  }

  fetch(feedUrl)
    .then(function(response) {
      if (!response.ok) {
        throw new Error('Failed to fetch skills feed: ' + response.status + ' ' + response.statusText);
      }
      return response.json();
    })
    .then(function(data) {
      if (!Array.isArray(data)) throw new Error('Skills feed JSON is not an array');

      var tagCounts = new Map();

      data.forEach(function(doc) {
        var documentSkills = new Set();

        if (doc.tags && Array.isArray(doc.tags)) {
          doc.tags.forEach(function(t) {
            if (t) documentSkills.add(t);
          });
        }

        documentSkills.forEach(function(skill) {
          tagCounts.set(skill, (tagCounts.get(skill) || 0) + 1);
        });
      });

      if (tagCounts.size === 0) return;

      // Case-insensitive lookup from canonical name to actual feed key
      var lowerToKey = new Map();
      tagCounts.forEach(function(_count, key) {
        lowerToKey.set(key.toLowerCase(), key);
      });

      var placedKeys = new Set();
      var groupsWrapper = document.createElement('div');
      groupsWrapper.className = 'skills-groups';

      CATEGORIES.forEach(function(cat) {
        var matched = [];
        cat.skills.forEach(function(skillName) {
          var actualKey = lowerToKey.get(skillName.toLowerCase());
          if (actualKey && !placedKeys.has(actualKey)) {
            placedKeys.add(actualKey);
            matched.push([actualKey, tagCounts.get(actualKey)]);
          }
        });

        if (matched.length === 0) return;

        matched.sort(function(a, b) {
          return b[1] - a[1] || a[0].localeCompare(b[0]);
        });

        var group = document.createElement('div');
        group.className = 'skills-group';

        var heading = document.createElement('div');
        heading.className = 'skills-group__title';
        heading.textContent = cat.title;
        group.appendChild(heading);

        var list = document.createElement('div');
        list.className = 'skills-group__list';
        matched.forEach(function(entry) {
          list.appendChild(createBadge(entry[0], entry[1]));
        });
        group.appendChild(list);

        groupsWrapper.appendChild(group);
      });

      // Remaining skills outside the 6 primary groups (toggleable)
      var remaining = [];
      tagCounts.forEach(function(count, key) {
        if (!placedKeys.has(key)) {
          remaining.push([key, count]);
        }
      });
      remaining.sort(function(a, b) {
        return b[1] - a[1] || a[0].localeCompare(b[0]);
      });

      var extraGroup = null;
      if (remaining.length > 0) {
        extraGroup = document.createElement('div');
        extraGroup.className = 'skills-group skill-hidden';

        var extraHeading = document.createElement('div');
        extraHeading.className = 'skills-group__title';
        extraHeading.textContent = 'Additional Technologies & Domains';
        extraGroup.appendChild(extraHeading);

        var extraList = document.createElement('div');
        extraList.className = 'skills-group__list';
        remaining.forEach(function(entry) {
          extraList.appendChild(createBadge(entry[0], entry[1]));
        });
        extraGroup.appendChild(extraList);
        groupsWrapper.appendChild(extraGroup);
      }

      container.className = '';
      container.innerHTML = '';
      container.appendChild(groupsWrapper);

      var actions = document.createElement('div');
      actions.className = 'skills-actions';

      if (extraGroup) {
        var btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'skills-show-toggle';
        btn.textContent = 'Show ' + remaining.length + ' more skills';
        var expanded = false;

        btn.addEventListener('click', function() {
          expanded = !expanded;
          if (expanded) {
            extraGroup.classList.remove('skill-hidden');
            btn.textContent = 'Show fewer skills';
          } else {
            extraGroup.classList.add('skill-hidden');
            btn.textContent = 'Show ' + remaining.length + ' more skills';
          }
        });
        actions.appendChild(btn);
      }

      var matrixLink = document.createElement('a');
      matrixLink.href = skillsUrl;
      matrixLink.className = 'skills-show-toggle';
      matrixLink.textContent = 'Open full skills matrix';
      actions.appendChild(matrixLink);

      container.appendChild(actions);

      container.style.transition = 'opacity 0.2s ease';
      container.style.opacity = '0';
      container.style.visibility = '';
      requestAnimationFrame(function() {
        requestAnimationFrame(function() { container.style.opacity = '1'; });
      });
    })
    .catch(function(err) {
      console.error('Failed to load categorized skills:', err);
      if (container) {
        container.style.visibility = '';
      }
    });
});
